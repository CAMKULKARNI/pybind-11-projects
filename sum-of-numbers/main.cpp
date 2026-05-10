#include <vector>
#include <omp.h>

#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

namespace py = pybind11;

int sum_of_numbers(const std::vector<int> &numbers)
{
    int sum = 0;
    int length = numbers.size();

#pragma omp parallel for reduction(+ : sum)
    for (int i = 0; i < length; i++)
    {
        sum += numbers[i];
    }
    return sum;
}

PYBIND11_MODULE(example, m)
{
    m.doc() = "pybind11 example plugin"; // optional module docstring

    m.def("sum_of_numbers", &sum_of_numbers, "A function which adds two numbers");
}
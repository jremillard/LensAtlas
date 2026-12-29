# Miniature camera lens, 4 elements, 5.78 mm, f/2.88

- lens: US7688523B2/example-6
- source: US7688523B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.78
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens". It has 4
elements and 8 aspheric surfaces. The focal length is 5.78 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.593 | 1.4 | 1.5318 / 56 | element 1, asphere |
| 3 | -2.732 | 0.22 | air | asphere |
| 4 | -5.977 | 0.55 | 1.6147 / 25.6 | element 2, asphere |
| 5 | 3.337 | 0.71 | air | asphere |
| 6 | 3.072 | 0.68 | 1.6147 / 25.6 | element 3, asphere |
| 7 | 5.148 | 1.07 | air | asphere |
| 8 | 2.977 | 0.97 | 1.5318 / 56 | element 4, asphere |
| 9 | 1.986 | 0.8 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.407508 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.504986 | -1.82428E-02 | -4.70154E-03 | -2.69071E-03 | 0 | 0 |
| 3 | -4.64024 | -3.27464E-02 | 8.81743E-03 | -3.99579E-03 | 0 | 0 |
| 4 | 12.2431 | -1.19046E-02 | 4.09868E-02 | -1.39908E-02 | 2.20502E-03 | 0 |
| 5 | 0.493645 | -4.52343E-02 | 3.88576E-02 | -1.4695E-02 | 4.18316E-03 | -6.00899E-04 |
| 6 | -3.36018 | -6.74829E-03 | 2.2585E-03 | -8.5334E-04 | 8.049E-05 | 1.123E-06 |
| 7 | -30 | 7.23468E-03 | -1.9593E-04 | -6.57004E-04 | 7.4816E-05 | -1.735E-06 |
| 8 | -8.95344 | -4.42224E-02 | 1.64693E-03 | 3.68129E-04 | -1.2282E-05 | -1.4177E-05 |
| 9 | -4.95017 | -2.75856E-02 | 2.53634E-03 | -2.86738E-04 | 2.0877E-05 | -1.153E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.78 | mm | 0.0231 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.41 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Image height 3.564 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.

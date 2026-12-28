# Miniature camera lens, 3 elements, 2.47 mm, f/2.5

- lens: US9244254B2/example-2
- source: US9244254B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.47
- f_number: 2.5
- half_field_deg: 42.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.47 mm at f/2.5, with a half field of 42.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.02 | 0.42 | 1.5438 / 55.6 | element 1, stop, asphere |
| 2 | 1.96 | 0.227 | air | asphere |
| 3 | 51.688 | 0.255 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -11.929 | 0.418 | air | asphere |
| 5 | 1.982 | 0.913 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 1.727 | 0.12 | air | asphere |
| 7 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.979E-03 | 9.314E-01 | -3.997E+00 | -1.952E+01 | 7.79E+01 | 3.143E+02 | -1.106E+03 |
| 2 | 0 | -2.583E-02 | -5.949E-02 | 3.212E+00 | -1.09E+01 | -2.567E+01 | 1.293E+02 | -1.255E+02 |
| 3 | 0 | -9.314E-01 | 4.109E+00 | -1.701E+01 | 3.585E+01 | -1.946E+01 | 7.63E+00 | -9.161E+01 |
| 4 | 0 | -1.045E+00 | 3.075E+00 | -7.237E+00 | 1.033E+01 | -2.013E+00 | 2.068E+00 | -3.957E+00 |
| 5 | 0 | -6.501E-01 | 3.372E-01 | -1.562E-01 | -2.154E-01 | 3.1E-01 | 1.855E-02 | -6.969E-02 |
| 6 | 0 | -2.523E-01 | 1.929E-02 | 3.111E-02 | -1.193E-02 | -7.721E-03 | 5.284E-03 | -8.925E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.47 | mm | 0.00988 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 18.15 | mm | 0.145 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 100.74 | mm | 0.806 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

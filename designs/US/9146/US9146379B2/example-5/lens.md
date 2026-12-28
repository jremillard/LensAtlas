# Miniature camera lens, 3 elements, 2.46 mm, f/2.5

- lens: US9146379B2/example-5
- source: US9146379B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.46
- f_number: 2.5
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.46 mm at f/2.5, with a half field of 43 degrees.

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
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.052 | 0.5 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 1.831 | 0.187 | air | asphere |
| 3 | 10.417 | 0.263 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -8.434 | 0.359 | air | asphere |
| 5 | 2.051 | 0.848 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 1.687 | 0.12 | air | asphere |
| 7 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.571 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.62E-02 | -3.773E-01 | 3.307E+00 | -6.735E+00 | -9.198E+01 | 5.829E+02 | -9.753E+02 |
| 2 | 0 | 2.68E-02 | 4.702E-01 | -6.25E-01 | 4.058E-01 | -2.902E+00 | 1.633E+01 | -1.344E+01 |
| 3 | 0 | -7.955E-01 | 3.973E+00 | -1.735E+01 | 4.145E+01 | -2.692E+01 | -3.107E+01 | 3.953E+01 |
| 4 | 0 | -9.554E-01 | 2.359E+00 | -5.559E+00 | 7.551E+00 | -2.88E+00 | 7.889E+00 | -4.91E+00 |
| 5 | 0 | -6.806E-01 | 3.604E-01 | -3.493E-01 | -1.065E-01 | 1.608E-01 | 3.38E-01 | -1.861E-01 |
| 6 | 0 | -2.736E-01 | 5.938E-02 | 6.999E-03 | -1.372E-02 | -2.128E-03 | 3.906E-03 | -8.554E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.46 | mm | 0.00984 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.78 | mm | 0.0302 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.76 | mm | 0.0701 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -94.1 | mm | 0.753 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

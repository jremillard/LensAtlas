# Miniature camera lens, 3 elements, 2.44 mm, f/2.5

- lens: US9244254B2/example-1
- source: US9244254B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.44
- f_number: 2.5
- half_field_deg: 42.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.44 mm at f/2.5, with a half field of 42.7 degrees.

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
- Half field: 42.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.04 | 0.396 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 2.201 | 0.278 | air | asphere |
| 3 | 125.618 | 0.259 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -14.232 | 0.378 | air | asphere |
| 5 | 1.914 | 0.913 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 1.737 | 0.12 | air | asphere |
| 7 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.528 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.639E-03 | 1.07E+00 | -3.922E+00 | -2.016E+01 | 7.498E+01 | 3.081E+02 | -1.097E+03 |
| 2 | 0 | -2.81E-03 | -1.371E-01 | 3.37E+00 | -9.748E+00 | -2.277E+01 | 1.283E+02 | -1.747E+02 |
| 3 | 0 | -9.117E-01 | 4.168E+00 | -1.704E+01 | 3.536E+01 | -2.068E+01 | 8.649E+00 | -7.136E+01 |
| 4 | 0 | -1.058E+00 | 3.044E+00 | -7.3E+00 | 1.019E+01 | -2.307E+00 | 1.513E+00 | -4.87E+00 |
| 5 | 0 | -6.571E-01 | 3.139E-01 | -1.594E-01 | -2.094E-01 | 3.162E-01 | 2.091E-02 | -7.241E-02 |
| 6 | 0 | -2.403E-01 | 1.316E-02 | 3.097E-02 | -1.16E-02 | -7.624E-03 | 5.286E-03 | -9.037E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.44 | mm | 0.00976 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 23.93 | mm | 0.191 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 44.23 | mm | 0.354 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

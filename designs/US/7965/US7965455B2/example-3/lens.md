# Miniature camera lens, 4 elements, 5.6 mm, f/2.8

- lens: US7965455B2/example-3
- source: US7965455B2
- example: Numerical Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.6
- f_number: 2.8
- half_field_deg: 33.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is 5.6 mm at f/2.8, with a
half field of 33.15 degrees.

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
- Half field: 33.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air |  |
| 2 | 3.028 | 0.908 | 1.53 / 55.8 | element 1, asphere |
| 3 | -19.343 | 0.408 | air | asphere |
| 4 | -105.349 | 0.653 | 1.649 / 15 | element 2, asphere |
| 5 | 10.109 | 0.9 | air | asphere |
| 6 | -3.428 | 1.067 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.424 | 0.35 | air | asphere |
| 8 | 13.691 | 0.85 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.594 | 0.75 | air | asphere |
| 10 | infinity | 0.145 | 1.518 / 64.1 |  |
| 11 | infinity | 0.939 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -11.15 | 3.971E-02 | -2.532E-02 | 8.104E-03 | -2.511E-03 | 0 | 0 | 0 |
| 3 | 9.485 | -2.456E-02 | -6.203E-03 | 4.22E-03 | -1.718E-03 | 0 | 0 | 0 |
| 4 | 0 | -1.67E-02 | -4.256E-03 | 9.533E-03 | -1.96E-03 | 0 | 0 | 0 |
| 5 | 1.361 | -3.411E-03 | -1.758E-03 | 2.888E-03 | -3.009E-05 | 0 | 0 | 0 |
| 6 | 1.397 | -9.966E-03 | -5.801E-04 | -8.434E-03 | 2.82E-03 | 0 | 0 | 0 |
| 7 | -4.117 | -7.337E-02 | 2.958E-02 | -1.299E-02 | 5.094E-03 | -2.024E-03 | 5.527E-04 | -5.686E-05 |
| 8 | 0 | -5.366E-02 | 1.56E-02 | -3.106E-03 | 3.671E-04 | -2.013E-05 | 0 | 0 |
| 9 | -6.45 | -2.777E-02 | 5.456E-03 | -7.957E-04 | 5.992E-05 | -1.974E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.99 | mm | 0.0399 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.963 | mm | 0.112 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants, aspheric terms.
- **Doubtful value** `f_element2` (calculated -14.1809): printed f2=-13.963 vs -14.181 at the d-line
  indices; it matches an e-line index (about 1.659), so the patent's focal lengths seem computed at
  another wavelength.

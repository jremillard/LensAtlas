# Miniature camera lens, 5 elements, 5.09 mm, f/2.69

- lens: US10578838B2/embodiment-5
- source: US10578838B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.09
- f_number: 2.69
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.09 mm at f/2.69, with a half field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.435 | air | stop |
| 2 | 1.294 | 0.599 | 1.545 / 56 | element 1, asphere |
| 3 | 11.077 | 0.127 | air | asphere |
| 4 | -9.827 | 0.24 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.008 | 0.278 | air | asphere |
| 6 | infinity | 0.129 | air |  |
| 7 | 13.788 | 0.336 | 1.66 / 20.4 | element 3, asphere |
| 8 | -44.78 | 0.359 | air | asphere |
| 9 | -5.077 | 0.31 | 1.566 / 37.4 | element 4, asphere |
| 10 | -5.461 | 1.082 | air | asphere |
| 11 | -4.338 | 0.471 | 1.544 / 56 | element 5, asphere |
| 12 | 7.263 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.376 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.14065 | 5.4645E-03 | 3.9073E-02 | -2.8221E-02 | 3.4461E-03 | 4.4285E-02 | 0 | 0 |
| 3 | -98.143 | -6.4288E-03 | 3.6556E-01 | -1.0488E+00 | 1.6999E+00 | -1.0251E+00 | 0 | 0 |
| 4 | 75.471 | 6.6345E-02 | 4.9952E-01 | -1.752E+00 | 3.4478E+00 | -3.2579E+00 | 9.5517E-01 | 0 |
| 5 | 9.8211 | 3.629E-02 | 7.839E-01 | -3.1167E+00 | 7.8149E+00 | -9.5704E+00 | 4.4723E+00 | 0 |
| 7 | 2.0568 | -1.8011E-01 | 1.8313E-01 | -3.2459E-01 | 1.0244E+00 | -9.3237E-01 | 2.4431E-01 | 0 |
| 8 | 78.192 | -2.1998E-01 | 3.4738E-02 | 2.0911E-01 | -2.5477E-01 | 4.3813E-01 | -2.3942E-01 | 0 |
| 9 | 8.1141 | -1.7678E-01 | -2.6233E-02 | -2.1901E-02 | 3.6756E-01 | -3.9377E-01 | 1.4661E-01 | -2.5763E-02 |
| 10 | -2.856 | -3.247E-02 | -5.1734E-02 | 1.6184E-01 | -1.0578E-01 | 1.1664E-02 | 8.9719E-03 | -2.3099E-03 |
| 11 | -16.756 | -1.6039E-01 | 1.1722E-01 | -6.0843E-02 | 2.1812E-02 | -4.678E-03 | 5.36E-04 | -2.5224E-05 |
| 12 | 6.6646 | -1.5049E-01 | 8.7396E-02 | -4.0851E-02 | 1.2407E-02 | -2.3592E-03 | 2.5107E-04 | -1.1079E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.09 | mm | 0.0204 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.28 | mm | 0.0342 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.01 | mm | 0.128 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -179.96 | mm | 1.44 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.92 | mm | 0.0394 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

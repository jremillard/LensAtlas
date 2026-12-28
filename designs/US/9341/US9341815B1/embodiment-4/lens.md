# Miniature camera lens, 3 elements, 2.18 mm, f/2.45

- lens: US9341815B1/embodiment-4
- source: US9341815B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: 2.45
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 2.18 mm at f/2.45, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.322 | 0.497 | 1.544 / 55.9 | element 1, asphere |
| 2 | -100 | 0.049 | air | asphere |
| 3 | infinity | 0.451 | air | stop |
| 4 | -1.123 | 0.604 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.458 | 0.153 | air | asphere |
| 6 | -1.681 | 0.314 | 1.544 / 55.9 | element 3, asphere |
| 7 | 0.902 | 0.5 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 |  |
| 9 | infinity | 0.116 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.52426 | -7.1027E-02 | 2.2864E-02 | -3.9409E-01 | 0 | 0 | 0 | 0 |
| 2 | 90 | -2.0029E-01 | 1.1469E-01 | -1.1786E+00 | 2.2456E+00 | 0 | 0 | 0 |
| 4 | -0.40217 | -2.4926E-01 | -1.0944E+01 | 1.0364E+02 | -6.4592E+02 | 2.7019E+03 | -6.2081E+03 | 5.7867E+03 |
| 5 | -2.4867 | -2.7091E-01 | -6.696E+00 | 4.8873E+01 | -1.8954E+02 | 4.1185E+02 | -4.4605E+02 | 1.876E+02 |
| 6 | -90 | -8.2354E-01 | 1.9367E+00 | -2.159E+00 | 1.4054E+00 | -5.4099E-01 | 1.1404E-01 | -1.0151E-02 |
| 7 | -8.153 | -5.3275E-01 | 8.0559E-01 | -8.274E-01 | 5.424E-01 | -2.2105E-01 | 5.0597E-02 | -4.8952E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.08 | mm | 0.00864 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.03 | mm | 0.00824 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

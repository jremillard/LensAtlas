# Miniature camera lens, 3 elements, 3.74 mm, f/2.65

- lens: US10031317B2/embodiment-6
- source: US10031317B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.65
- half_field_deg: 19.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
image capturing device". It has 3 elements and 6 aspheric surfaces. The focal length is 3.74 mm at
f/2.65, with a half field of 19.8 degrees.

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
- Half field: 19.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.019 | 0.897 | 1.544 / 55.9 | element 1, asphere |
| 2 | -29.138 | 0.043 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | -21.304 | 0.398 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.942 | 0.386 | air | asphere |
| 6 | -1.327 | 0.913 | 1.65 / 21.5 | element 3, asphere |
| 7 | -1.878 | 0.3 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 |  |
| 9 | infinity | 0.664 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.84746 | 6.0185E-02 | 2.318E-01 | -7.1377E-01 | 1.2625E+00 | -8.3928E-01 | 0 |
| 2 | 89.755 | -4.0702E-02 | 1.9275E-02 | -2.0031E-01 | -1.1922E+00 | 2.3049E+00 | 0 |
| 4 | 29.088 | -3.5025E-02 | 1.8905E-02 | 1.639E-01 | -2.7786E+00 | 5.039E+00 | 0 |
| 5 | -90 | 1.8765E+00 | -1.6625E+01 | 1.2879E+02 | -5.5827E+02 | 1.2666E+03 | -1.0836E+03 |
| 6 | 2.0093 | -1.6625E-01 | -5.7407E-01 | 3.3326E+00 | -1.1696E+01 | 1.8123E+01 | 2.3398E+01 |
| 7 | -0.9333 | -5.271E-02 | -2.7752E-01 | 8.3666E-01 | -1.4095E+00 | 1.1764E+00 | -3.8722E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.83 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.72 | mm | 0.0218 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -20.02 | mm | 0.16 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

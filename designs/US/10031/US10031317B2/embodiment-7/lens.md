# Miniature camera lens, 3 elements, 3.72 mm, f/2.7

- lens: US10031317B2/embodiment-7
- source: US10031317B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.72
- f_number: 2.7
- half_field_deg: 18.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
image capturing device". It has 3 elements and 6 aspheric surfaces. The focal length is 3.72 mm at
f/2.7, with a half field of 18.6 degrees.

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
- Half field: 18.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.242 | air | stop |
| 2 | 1.074 | 0.46 | 1.535 / 55.7 | element 1, asphere |
| 3 | -8.134 | 0.08 | air | asphere |
| 4 | -26.845 | 1 | 1.65 / 21.5 | element 2, asphere |
| 5 | 1.598 | 0.396 | air | asphere |
| 6 | -1.731 | 1 | 1.535 / 55.7 | element 3, asphere |
| 7 | -2.801 | 0.2 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 |  |
| 9 | infinity | 0.381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.85313 | 5.4283E-02 | 2.2277E-01 | -9.2927E-01 | 1.8545E+00 | -1.3577E+00 | 0 |
| 3 | 90 | 3.4274E-03 | 4.7082E-02 | -6.4559E-01 | 2.3698E+00 | -2.3609E+00 | 0 |
| 4 | 68.053 | -5.7314E-02 | 2.6602E-02 | -3.3582E-01 | 1.8343E+00 | -2.1992E+00 | 0 |
| 5 | -90 | 2.2856E+00 | -2.0815E+01 | 1.4298E+02 | -5.8251E+02 | 1.2667E+03 | -1.0836E+03 |
| 6 | 1.9949 | -3.8531E-01 | -1.8537E+00 | 6.081E+00 | -2.2524E+00 | -9.5794E+01 | 2.0605E+02 |
| 7 | 2.7724 | -1.5014E-01 | -2.1834E-01 | 5.9345E-01 | -8.1872E-01 | 5.4634E-01 | -1.4227E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.8 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.56 | mm | 0.1 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

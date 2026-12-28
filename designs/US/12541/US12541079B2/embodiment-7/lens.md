# Miniature camera lens, 3 elements, 1.15 mm, f/1.37

- lens: US12541079B2/embodiment-7
- source: US12541079B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.15
- f_number: 1.37
- half_field_deg: 29.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 1.15 mm at f/1.37, with a half field of 29.7 degrees.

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
- Half field: 29.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop |
| 2 | 0.9074 | 0.667 | 1.544 / 56 | element 1, asphere |
| 3 | -1.1884 | 0.085 | air | asphere |
| 4 | -0.3838 | 0.18 | 1.697 / 16.3 | element 2, asphere |
| 5 | -0.4731 | 0.03 | air | asphere |
| 6 | 0.6461 | 0.237 | 1.697 / 16.3 | element 3, asphere |
| 7 | 0.5355 | 0.119 | air | asphere |
| 8 | infinity | 0.15 | 1.517 / 64.2 |  |
| 9 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -22.0873 | 2.6163455E+00 | -1.7300444E+01 | 4.4020012E+01 | 4.0552741E+01 | -4.3182932E+02 | 0 | 0 |
| 3 | 0.509475 | -1.8398493E+00 | 7.6797301E+00 | -5.3892332E+01 | 3.3317225E+02 | -9.2071719E+02 | 8.3936675E+02 | 0 |
| 4 | -1.27382 | 2.3905249E+00 | -3.6243324E+00 | -3.206085E+01 | 4.2208744E+02 | -1.7146708E+03 | 3.3463884E+03 | -2.8755574E+03 |
| 5 | -1.96168 | 1.3936833E-01 | 2.4772688E+01 | -2.9326453E+02 | 2.0005529E+03 | -8.0436554E+03 | 1.7578117E+04 | -1.5563005E+04 |
| 6 | -3.14344 | -2.6528581E+00 | 2.6579062E+01 | -2.8808032E+02 | 1.6905968E+03 | -5.8768859E+03 | 1.0437276E+04 | -6.9813127E+03 |
| 7 | -2.11388 | -3.7532343E+00 | 3.323852E+01 | -2.6542788E+02 | 1.3256376E+03 | -4.1751587E+03 | 7.9887937E+03 | -8.3783509E+03 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 3.6521322E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.15 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.07 | mm | 0.00856 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.96 | mm | 0.136 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -37.47 | mm | 0.3 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

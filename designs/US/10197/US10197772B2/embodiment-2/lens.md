# Camera lens, 5 elements, 6.3 mm, f/1.62

- lens: US10197772B2/embodiment-2
- source: US10197772B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.3
- f_number: 1.62
- half_field_deg: 29.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens system,
image capturing unit and electronic device". It has 5 elements and 6 aspheric surfaces. The focal
length is 6.3 mm at f/1.62, with a half field of 29.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.619 | 1.2 | 1.923 / 20.9 | element 1 |
| 2 | -19.647 | 2.491 | air |  |
| 3 | -2.89 | 2.023 | 1.65 / 21.5 | element 2, asphere |
| 4 | -9.478 | 0.165 | air | asphere |
| 5 | 13.652 | 4.311 | 1.804 / 46.5 | element 3 |
| 6 | -5.907 | -0.594 | air |  |
| 7 | infinity | 4.157 | air | stop |
| 8 | -45.959 | 1.826 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.767 | 0.299 | air | asphere |
| 10 | -1.507 | 0.8 | 1.65 / 21.5 | element 5, asphere |
| 11 | -4.784 | 2 | air | asphere |
| 12 | infinity | 0.55 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.104 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.8573 | 4.058E-03 | -1.873E-04 | 0 | 0 |
| 4 | 5.5877 | 8.5773E-03 | 1.1328E-04 | 0 | 0 |
| 8 | -99 | 1.7438E-03 | -2.317E-04 | -6.3537E-05 | 6.6087E-06 |
| 9 | -6.1499 | -9.6193E-03 | 7.6908E-04 | -9.525E-05 | 1.0083E-05 |
| 10 | -6.9026 | -1.3135E-02 | 3.2825E-04 | 1.7353E-04 | -8.4039E-06 |
| 11 | -82.437 | -8.9365E-03 | 7.4608E-04 | -1.0667E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 35.51 | mm | 0.284 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.27 | mm | 0.0582 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.69 | mm | 0.0455 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.33 | mm | 0.0266 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.74 | mm | 0.0299 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

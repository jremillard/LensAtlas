# Miniature camera lens, 3 elements, 2.14 mm, f/2.45

- lens: US9341815B1/embodiment-3
- source: US9341815B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.14
- f_number: 2.45
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 2.14 mm at f/2.45, with a half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.301 | 0.43 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.851 | 0.017 | air | asphere |
| 3 | infinity | 0.622 | air | stop |
| 4 | -0.791 | 0.4 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.396 | 0.105 | air | asphere |
| 6 | 54.326 | 0.27 | 1.544 / 55.9 | element 3, asphere |
| 7 | 0.547 | 0.5 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 |  |
| 9 | infinity | 0.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.2309 | -2.0989E-01 | -1.3416E-01 | -3.872E-01 | 0 | 0 | 0 | 0 |
| 2 | -5.1604 | -3.1211E-01 | 1.9459E-01 | -1.6843E+00 | 3.6738E+00 | 0 | 0 | 0 |
| 4 | -2.1369 | -4.0996E-01 | -3.9735E+00 | 8.2354E+00 | 2.4921E+01 | 1.1817E+02 | -6.8028E+02 | 7.2786E+02 |
| 5 | -1.8711 | 6.6916E-01 | -1.1643E+01 | 7.0137E+01 | -2.9901E+02 | 7.9971E+02 | -1.0639E+03 | 5.3735E+02 |
| 6 | -87.5 | -2.0471E-01 | -1.0691E+00 | 4.5319E+00 | -7.7897E+00 | 6.8714E+00 | -3.0303E+00 | 5.2993E-01 |
| 7 | -7.8929 | -4.5973E-01 | 5.7982E-01 | -5.5505E-01 | 3.101E-01 | -8.8307E-02 | -1.9287E-04 | 4.4213E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.00856 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.41 | mm | 0.0193 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.08 | mm | 0.00864 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.02 | mm | 0.00816 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

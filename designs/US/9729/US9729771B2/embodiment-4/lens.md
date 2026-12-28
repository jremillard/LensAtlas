# Miniature camera lens, 3 elements, 2.413 mm, f/2.2

- lens: US9729771B2/embodiment-4
- source: US9729771B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.413
- f_number: 2.2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 2.413 mm at
f/2.2, with a half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.851312071 | 0.495164789 | 1.535 / 56.07 | element 1, asphere |
| 2 | 2.24 | 0.132891037 | air | asphere |
| 3 | infinity | 0.281052598 | air | stop |
| 4 | -1.129309605 | 0.334690731 | 1.643 / 22.47 | element 2, asphere |
| 5 | -1.84 | 0.221643734 | air | asphere |
| 6 | 1.114126731 | 0.505618418 | 1.544 / 56.09 | element 3, asphere |
| 7 | 1.33 | 0.118863173 | air | asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 9 | infinity | 0.60007552 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.122106 | -6.4332E-04 | -2.58026E-02 | 1.00186E+00 | -4.23805E+00 | 9.91922E+00 | -1.17917E+01 | 8.8741E+00 |
| 2 | 14.5448 | -9.87186E-02 | 2.63247E+00 | -5.88099E+01 | 5.75648E+02 | -3.00096E+03 | 7.91934E+03 | -8.51578E+03 |
| 4 | 0.853809 | -7.81909E-01 | -8.49939E-01 | 3.03407E+01 | -3.11976E+02 | 1.45641E+03 | -2.89774E+03 | 1.35594E+03 |
| 5 | 0.448992 | -1.6931E+00 | 5.85139E+00 | -1.67037E+01 | 2.77661E+01 | -5.4662E+00 | -2.59816E+01 | 1.43091E+01 |
| 6 | -14.4104 | -7.9092E-01 | 4.9829E-01 | 2.9354E-01 | -3.15288E-01 | -9.6693E-02 | 1.67006E-01 | -4.43712E-02 |
| 7 | -3.6109 | -5.19895E-01 | 4.24519E-01 | -3.12444E-01 | 1.42703E-01 | -2.76209E-02 | -3.11872E-03 | 1.34499E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4125 | mm | 0.00965 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.276 | mm | 0.0182 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.539 | mm | 0.0443 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.822 | mm | 0.0546 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 36 deg | 1.792 | mm | 0.0358 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, refractive indices, Abbe numbers, distance to the image.
- The last space is 0.55007551 plus the 0.050000011 printed at the image plane (total HOS 2.900).
- **Doubtful value** `f_element3` (calculated 6.91306): R7 is printed only as 1.33E+00; with it
  element 3 gives 6.913, printed 6.822 (rounding and index wavelength).

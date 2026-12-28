# Miniature camera lens, 4 elements, 3.22 mm, f/2.06

- lens: US9995908B2/embodiment-8
- source: US9995908B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: 2.06
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.22 mm at f/2.06, with a half field of 40.2 degrees.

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
| 1 | 1.3 | 0.556 | 1.434 / 94.8 | element 1, asphere |
| 2 | 7.65 | 0.041 | air | asphere |
| 3 | infinity | 0.541 | air | stop |
| 4 | -1.707 | 0.23 | 1.671 / 19.5 | element 2, asphere |
| 5 | -3.529 | 0.233 | air | asphere |
| 6 | 2.607 | 0.521 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.961 | 0.373 | air | asphere |
| 8 | 1.748 | 0.493 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.995 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.354 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.95397 | 1.2684E-02 | 3.2375E-01 | -1.383E+00 | 3.0274E+00 | -3.1821E+00 | 1.1812E+00 | 0 |
| 2 | 87.257 | -8.2154E-02 | 2.1682E-01 | -1.0609E+00 | 1.8253E+00 | -1.8199E+00 | 5.6596E-01 | 0 |
| 4 | -20.395 | -8.8566E-01 | 1.5126E+00 | -3.2847E+00 | 5.5129E+00 | -4.4741E+00 | 1.4022E+00 | 0 |
| 5 | -32.531 | -5.3477E-01 | 2.4173E-01 | 5.516E-01 | -1.3565E+00 | 1.6287E+00 | -6.3978E-01 | 0 |
| 6 | -1.3048 | -6.1793E-02 | -2.8766E-01 | 6.0092E-01 | -5.8777E-01 | 3.1539E-01 | -9.0716E-02 | 1.0923E-02 |
| 7 | -13.226 | 1.1339E-01 | -3.7134E-01 | 4.5638E-01 | -2.9227E-01 | 1.052E-01 | -2.0354E-02 | 1.6333E-03 |
| 8 | -3.1628 | -3.377E-01 | 1.9519E-02 | 1.0723E-01 | -5.6358E-02 | 1.2932E-02 | -1.4522E-03 | 6.4824E-05 |
| 9 | -3.5121 | -1.8736E-01 | 8.3919E-02 | -2.295E-02 | 2.732E-03 | 1.4849E-04 | -6.3753E-05 | 3.9779E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.0129 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.19 | mm | 0.0415 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.41 | mm | 0.0273 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.52 | mm | 0.0442 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

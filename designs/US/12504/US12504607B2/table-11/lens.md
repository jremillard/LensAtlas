# Miniature camera lens, 8 elements, 9.334 mm, f/1.7941

- lens: US12504607B2/table-11
- source: US12504607B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.334
- f_number: 1.7941
- half_field_deg: 40.46
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens
system". It has 8 elements and 16 aspheric surfaces. The focal length is 9.334 mm at f/1.79, with a
half field of 40.46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm (green), see the notes. The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.45885 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.5389 | 0.5651 | 1.546 / 56 | element 1, asphere |
| 2 | 3.9835 | 0.1213 | air | asphere |
| 3 | 3.7155 | 1.1672 | 1.537 / 55.7 | element 2, asphere |
| 4 | 23.2749 | 0.0579 | air | asphere |
| 5 | 15.0299 | 0.28 | 1.667 / 20.4 | element 3, asphere |
| 6 | 5.9122 | 0.3158 | air | asphere |
| 7 | 9.1491 | 0.4452 | 1.537 / 55.7 | element 4, asphere |
| 8 | 16.6063 | 0.7885 | air | asphere |
| 9 | -23.4248 | 0.5012 | 1.667 / 20.4 | element 5, asphere |
| 10 | 131.66 | 0.4855 | air | asphere |
| 11 | 89.0644 | 0.6282 | 1.644 / 23.5 | element 6, asphere |
| 12 | 33.3967 | 0.5268 | air | asphere |
| 13 | 4.4961 | 0.8207 | 1.57 / 37.4 | element 7, asphere |
| 14 | 121.552 | 0.528 | air | asphere |
| 15 | 4.342 | 0.4 | 1.537 / 55.7 | element 8, asphere |
| 16 | 1.9705 | 2.0537 | air | asphere |
| 17 | infinity | 0.21 | 1.518 / 64.2 |  |
| 18 | infinity | 0.3833 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.93 | 1.13E-02 | -3.48E-03 | 9.41E-04 | -6.43E-04 | 4.42E-04 | -2.43E-04 | 9.43E-05 |
| 2 | -20.5 | 2.08E-02 | -2.26E-02 | 1.35E-02 | -6.79E-03 | 2.8E-03 | -9.01E-04 | 2.25E-04 |
| 3 | -4.79 | -2.07E-03 | 1.71E-04 | -2.83E-03 | 4.3E-03 | -3.37E-03 | 1.78E-03 | -6.51E-04 |
| 4 | -61.9 | -1.31E-03 | -4.59E-03 | 3.65E-03 | -8.32E-04 | -1.25E-03 | 1.72E-03 | -1.15E-03 |
| 5 | 28.7 | -1.19E-03 | -3.92E-03 | 4.64E-03 | -2.55E-03 | 2.57E-04 | 8.49E-04 | -7.99E-04 |
| 6 | 5.88 | -3.21E-03 | -1.74E-03 | 6.26E-03 | -1.19E-02 | 1.59E-02 | -1.51E-02 | 1.04E-02 |
| 7 | -11.7 | -4.78E-03 | 5.05E-03 | -1.54E-02 | 3.03E-02 | -3.92E-02 | 3.5E-02 | -2.22E-02 |
| 8 | 24.7 | -5.53E-03 | 1.79E-03 | -3.41E-03 | 5.02E-03 | -5.33E-03 | 4.54E-03 | -3.14E-03 |
| 9 | -1.33 | -1.66E-02 | 2.09E-03 | -2.08E-03 | 4.07E-04 | 1.91E-03 | -3.54E-03 | 3.39E-03 |
| 10 | 96.5 | -1.87E-02 | -5.39E-04 | 1.1E-02 | -2.09E-02 | 2.31E-02 | -1.74E-02 | 9.3E-03 |
| 11 | -96.2 | -2.98E-02 | 1.14E-02 | -9.63E-03 | 1.31E-02 | -1.31E-02 | 8.55E-03 | -3.84E-03 |
| 12 | 69.5 | -4.32E-02 | 6.37E-03 | 4.01E-04 | 1.24E-03 | -1.86E-03 | 1.11E-03 | -3.98E-04 |
| 13 | -7.96 | 6.31E-03 | -1.42E-02 | 5.96E-03 | -1.69E-03 | 3.68E-04 | -6.67E-05 | 9.32E-06 |
| 14 | -95.1 | 2.69E-02 | -1.04E-02 | -4.97E-04 | 1.61E-03 | -6.46E-04 | 1.46E-04 | -2.19E-05 |
| 15 | -37.8 | -7.4E-02 | 2.67E-02 | -8.15E-03 | 2E-03 | -3.47E-04 | 4.19E-05 | -3.55E-06 |
| 16 | -7.83 | -5.07E-02 | 1.75E-02 | -4.75E-03 | 9.93E-04 | -1.56E-04 | 1.8E-05 | -1.53E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.54E-05 | 4.84E-06 |
| 2 | -4.41E-05 | 6.79E-06 |
| 3 | 1.67E-04 | -2.99E-05 |
| 4 | 4.87E-04 | -1.41E-04 |
| 5 | 3.94E-04 | -1.25E-04 |
| 6 | -5.17E-03 | 1.86E-03 |
| 7 | 1.01E-02 | -3.32E-03 |
| 8 | 1.7E-03 | -6.94E-04 |
| 9 | -2.07E-03 | 8.53E-04 |
| 10 | -3.58E-03 | 9.91E-04 |
| 11 | 1.22E-03 | -2.77E-04 |
| 12 | 9.54E-05 | -1.58E-05 |
| 13 | -8.77E-07 | 4.54E-08 |
| 14 | 2.3E-06 | -1.71E-07 |
| 15 | 2.15E-07 | -9.34E-09 |
| 16 | 9.48E-08 | -4.27E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.334 | mm | 0.0373 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 40.1006 | mm | 0.321 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.0711 | mm | 0.0646 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.8039 | mm | 0.118 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 37.1928 | mm | 0.298 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -29.7979 | mm | 0.238 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -83.334 | mm | 0.667 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.1715 | mm | 0.0654 | printed | TABLE-US-00011 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -7.1443 | mm | 0.0572 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.6537 | mm | 0.0106 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.45885 deg | 8.516 | mm | 0.17 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `bf` (calculated 2.64067): printed BFL 2.6537 is the table distance including
  the 0.0067 thickness listed on the image-plane row S19; paraxial focus is 2.641.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. The
  aspheric terms are printed with few digits, and rounding alone can cause this.
- Index: the patent does not say for which light it is. 4 of the 6 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.

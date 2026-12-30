# Miniature camera lens, 8 elements, 8.155 mm

- lens: US12339424B2/table-1
- source: US12339424B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.155
- f_number: 1.75
- half_field_deg: 40.5
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system
and camera module". It has 8 elements and 16 aspheric surfaces. The focal length is 8.155 mm, with a
half field of 40.5 degrees.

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
- Half field: 40.4966 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.234 | 1.202 | 1.546 / 56 | element 1, asphere |
| 2 | 26.65 | 0.04 | air | asphere |
| 3 | 9.269 | 0.285 | 1.644 / 23.5 | element 2, asphere |
| 4 | 4.164 | 0.451 | air | asphere |
| 5 | 13.849 | 0.505 | 1.537 / 55.7 | element 3, asphere |
| 6 | 94.75 | 0.331 | air | asphere |
| 7 | 418.688 | 0.564 | 1.644 / 23.5 | element 4, asphere |
| 8 | 98.526 | 0.737 | air | asphere |
| 9 | -33.561 | 0.431 | 1.546 / 56 | element 5, asphere |
| 10 | -26.31 | 0.385 | air | asphere |
| 11 | 14.163 | 0.452 | 1.57 / 37.4 | element 6, asphere |
| 12 | 4.607 | 0.174 | air | asphere |
| 13 | 2.377 | 0.55 | 1.546 / 56 | element 7, asphere |
| 14 | 21.284 | 0.604 | air | asphere |
| 15 | 39.157 | 0.52 | 1.537 / 55.7 | element 8, asphere |
| 16 | 2.755 | 1.583 | air | asphere |
| 17 | infinity | 0.21 | 1.518 / 64.2 |  |
| 18 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.14 | 6.96E-03 | -8.61E-03 | 1.38E-02 | -1.33E-02 | 8.44E-03 | -3.69E-03 | 1.15E-03 |
| 2 | 95.4 | -2.82E-02 | 1.39E-01 | -3.53E-01 | 5.46E-01 | -5.66E-01 | 4.13E-01 | -2.18E-01 |
| 3 | 9.96 | -3.42E-02 | 1.41E-01 | -3.8E-01 | 6.16E-01 | -6.65E-01 | 5.05E-01 | -2.78E-01 |
| 4 | 0.711 | -1.06E-02 | 3.64E-02 | -1.43E-01 | 3.14E-01 | -4.59E-01 | 4.71E-01 | -3.48E-01 |
| 5 | 46.9 | 2.13E-02 | -1.16E-01 | 3.57E-01 | -7.22E-01 | 9.87E-01 | -9.47E-01 | 6.53E-01 |
| 6 | 95 | -2.9E-03 | 1.77E-02 | -1.33E-01 | 4.12E-01 | -7.84E-01 | 9.96E-01 | -8.81E-01 |
| 7 | 65.7 | -3.1E-02 | 1.09E-01 | -4.37E-01 | 1.06E+00 | -1.72E+00 | 1.95E+00 | -1.58E+00 |
| 8 | -73.1 | 2.42E-03 | -6.27E-02 | 1.6E-01 | -2.73E-01 | 3.14E-01 | -2.54E-01 | 1.47E-01 |
| 9 | -68.6 | 4.57E-04 | 1.1E-02 | -5.81E-02 | 9.56E-02 | -9.51E-02 | 6.47E-02 | -3.15E-02 |
| 10 | 70.1 | 1.8E-02 | -2.38E-02 | -7.44E-03 | 3.15E-02 | -3.49E-02 | 2.39E-02 | -1.13E-02 |
| 11 | 18.1 | 7.06E-03 | 3.08E-03 | -1.42E-02 | 1.31E-02 | -7.6E-03 | 3.1E-03 | -9.26E-04 |
| 12 | -27.9 | -5.37E-02 | 2.03E-02 | -2.89E-04 | -4.99E-03 | 3.22E-03 | -1.13E-03 | 2.56E-04 |
| 13 | -11 | 4.11E-02 | -6.25E-02 | 4.57E-02 | -2.38E-02 | 8.49E-03 | -2.12E-03 | 3.77E-04 |
| 14 | 16.5 | 5.53E-02 | -4.4E-02 | 2.34E-02 | -9.87E-03 | 3.08E-03 | -6.95E-04 | 1.14E-04 |
| 15 | 51.1 | -8.35E-02 | 2.99E-02 | -7.42E-03 | 1.81E-03 | -3.94E-04 | 6.36E-05 | -7.24E-06 |
| 16 | -10.1 | -5.15E-02 | 2.01E-02 | -5.86E-03 | 1.29E-03 | -2.18E-04 | 2.78E-05 | -2.66E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.58E-04 | 4.2E-05 |
| 2 | 8.4E-02 | -2.37E-02 |
| 3 | 1.11E-01 | -3.27E-02 |
| 4 | 1.87E-01 | -7.3E-02 |
| 5 | -3.29E-01 | 1.21E-01 |
| 6 | 5.53E-01 | -2.48E-01 |
| 7 | 9.27E-01 | -3.94E-01 |
| 8 | -6.19E-02 | 1.9E-02 |
| 9 | 1.12E-02 | -2.91E-03 |
| 10 | 3.81E-03 | -9.18E-04 |
| 11 | 2.04E-04 | -3.31E-05 |
| 12 | -3.96E-05 | 4.27E-06 |
| 13 | -4.86E-05 | 4.53E-06 |
| 14 | -1.36E-05 | 1.19E-06 |
| 15 | 5.83E-07 | -3.33E-08 |
| 16 | 1.88E-07 | -9.79E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.1546 | mm | 0.0326 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.6229 | mm | 0.053 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.003 | mm | 0.096 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 30.1617 | mm | 0.241 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -200.2009 | mm | 1.6 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 218.5422 | mm | 1.75 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.1918 | mm | 0.0975 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 4.8525 | mm | 0.0388 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -5.5511 | mm | 0.0444 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.4966 deg | 7.145 | mm | 0.143 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.1833 | mm | 0.00873 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, back focus, radii, refractive indices, Abbe numbers, conic constants, thicknesses,
  distance to the image, aspheric terms.
- TABLE 21 prints f number 1.75, but the aspheric coefficients of TABLE 2 are given to three digits
  only, which is not enough to trace rays at that aperture, so no F-number is stated here. Rows 17
  and 18 are flat.
- **Doubtful value** `ih` (no ray gets through): the three-digit coefficients do not allow the chief
  ray to be traced to the full field (at 10 deg it lands at 1.46, consistent with f tan w).
- **Doubtful value** `bf` (calculated 2.16592): printed BFL 2.1833 = 1.583+0.21+0.375+0.015 is the
  distance to the image plane; the paraxial focus lies 0.017 before it.
- Aperture: the text prints this F-number.
- Index: the patent does not say for which light it is. 3 of the 5 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.

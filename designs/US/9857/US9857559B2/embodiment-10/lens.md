# Miniature camera lens, 6 elements, 4.85 mm, f/2.4

- lens: US9857559B2/embodiment-10
- source: US9857559B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.85
- f_number: 2.4
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.85 mm at f/2.4, with a half field of 22 degrees.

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
- Half field: 22.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.316 | air | stop |
| 2 | 1.741 | 0.616 | 1.544 / 55.9 | element 1, asphere |
| 3 | -22.152 | 0.094 | air | asphere |
| 4 | -30.338 | 0.245 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.62 | 0.489 | air | asphere |
| 6 | -9.153 | 0.47 | 1.544 / 55.9 | element 3, asphere |
| 7 | -11.47 | 0.701 | air | asphere |
| 8 | -1.429 | 0.261 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.506 | 0.02 | air | asphere |
| 10 | 2.507 | 0.608 | 1.544 / 55.9 | element 5, asphere |
| 11 | 4.119 | 0.919 | air | asphere |
| 12 | -2.966 | 0.349 | 1.64 / 23.3 | element 6, asphere |
| 13 | 40.023 | 0.25 | air | asphere |
| 14 | infinity | 0.248 | 1.517 / 64.2 |  |
| 15 | infinity | 0.196 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.19874 | 1.6992E-03 | -8.6575E-03 | 3.9198E-02 | -8.4097E-02 | 8.1967E-02 | -3.6456E-02 |
| 3 | -1 | -8.6921E-02 | 1.4011E-01 | -4.3001E-02 | -1.5868E-01 | 1.9121E-01 | -7.1793E-02 |
| 4 | -50 | -1.858E-01 | 3.6387E-01 | -2.8759E-01 | 5.5728E-03 | 1.6116E-01 | -7.3135E-02 |
| 5 | -30.729 | -8.2305E-02 | 2.2441E-01 | -1.8975E-01 | 6.8894E-02 | 3.7131E-02 | -6.0985E-03 |
| 6 | -1 | -1.1346E-01 | -2.458E-02 | -3.7457E-03 | 3.7163E-02 | -7.5224E-02 | 5.3857E-02 |
| 7 | -26.703 | -5.7516E-02 | -4.689E-02 | 9.3117E-03 | 3.164E-03 | -4.5081E-03 | 3.0069E-03 |
| 8 | -2.9843 | 2.4193E-01 | -4.8839E-01 | 4.7021E-01 | -3.3811E-01 | 1.3801E-01 | -2.2905E-02 |
| 9 | -0.18604 | 1.4465E-01 | -1.6127E-01 | 1.311E-01 | -8.3386E-02 | 3.1585E-02 | -4.7021E-03 |
| 10 | -11.315 | -1.669E-01 | 1.123E-01 | -5.1886E-02 | 1.1427E-02 | -1.8534E-03 | -5.0751E-04 |
| 11 | -35.618 | -4.7542E-02 | -2.4636E-03 | 2.8646E-02 | -1.956E-02 | 4.4047E-03 | -3.4496E-04 |
| 12 | -12.753 | -5.95E-02 | 2.5898E-02 | -2.4445E-03 | -3.5334E-04 | -9.1457E-05 | -1.9867E-05 |
| 13 | 50 | -3.532E-02 | 9.7534E-03 | -1.9535E-03 | 3.1454E-04 | -7.1451E-05 | 4.4475E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.85 | mm | 0.0194 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.25 | mm | 0.05 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -89.68 | mm | 0.717 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 134.16 | mm | 1.07 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.39 | mm | 0.0831 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.3 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated 135.297): very weak lens (134.16), the rounded radii
  and index give 135.3.

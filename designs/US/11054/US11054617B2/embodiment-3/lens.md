# Miniature camera lens, 6 elements, 3.812 mm, f/1.75

- lens: US11054617B2/embodiment-3
- source: US11054617B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.812
- f_number: 1.75
- half_field_deg: 36.81
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Imaging optical lens
having lenses of +−−−+− refractive powers". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.812 mm at f/1.75, with a half field of 36.81 degrees.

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
- Half field: 36.8095 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.482 | air | stop in the patent, stop |
| 2 | 1.508 | 0.782 | 1.5277 / 63.8 | 1 in the patent, element 1, asphere |
| 3 | 4.945 | 0.086 | air | 2 in the patent, asphere |
| 4 | 4.375 | 0.227 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 3.204 | 0.3 | air | 4 in the patent, asphere |
| 6 | -56.031 | 0.423 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -66.544 | 0.106 | air | 6 in the patent, asphere |
| 8 | 162.282 | 0.311 | 1.615 / 25.92 | 7 in the patent, element 4, asphere |
| 9 | 9.932 | 0.193 | air | 8 in the patent, asphere |
| 10 | 4.895 | 0.75 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -1.487 | 0.168 | air | 10 in the patent, asphere |
| 12 | -5.555 | 0.349 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.251 | 0.554 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.284 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.243 | -2.43E-03 | 9.45E-02 | -2.65E-01 | 4.62E-01 | -4.49E-01 | 2.31E-01 | -4.84E-02 |
| 3 | 15 | -4.2E-02 | -9.71E-02 | 3.84E-01 | -6.72E-01 | 6.27E-01 | -3.03E-01 | 5.44E-02 |
| 4 | 9.27 | -1.32E-01 | 5.96E-02 | 9.76E-02 | -2.41E-01 | 2.73E-01 | -1.63E-01 | 3.84E-02 |
| 5 | 9.12 | -1.31E-01 | 1.47E-01 | -4.4E-01 | 1.18E+00 | -1.85E+00 | 1.48E+00 | -4.8E-01 |
| 6 | 409 | -1.36E-01 | 1.55E-01 | -7.67E-01 | 1.65E+00 | -2.05E+00 | 1.3E+00 | -3.09E-01 |
| 7 | -500 | -1.63E-01 | -1.27E-01 | 9.54E-01 | -2.79E+00 | 3.82E+00 | -2.55E+00 | 6.72E-01 |
| 8 | 500 | -2.37E-01 | -3.8E-03 | 7.05E-01 | -1.78E+00 | 2.02E+00 | -1.1E+00 | 2.26E-01 |
| 9 | -5.69 | -2.56E-01 | 1.62E-01 | -8.37E-02 | 2.98E-02 | 1.24E-02 | -1.37E-02 | 2.86E-03 |
| 10 | -35.1 | 1.38E-02 | -8.7E-02 | 5.35E-02 | -3.29E-02 | 1.16E-02 | -1.9E-03 | 1.31E-04 |
| 11 | -9.23 | 9.79E-02 | -4.16E-02 | -6.18E-03 | 6.33E-03 | -1.41E-03 | 1.15E-04 | -1.95E-06 |
| 12 | -0.873 | -1.51E-01 | 8.76E-02 | -2.6E-02 | 6.5E-03 | -1.39E-03 | 1.87E-04 | -1.1E-05 |
| 13 | -9.7 | -1.23E-01 | 6.77E-02 | -2.8E-02 | 7.29E-03 | -1.14E-03 | 1.02E-04 | -4.04E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.812 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.796 | mm | 0.0304 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.392 | mm | 0.155 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -657.955 | mm | 5.26 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.06 | mm | 0.136 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.176 | mm | 0.0174 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.866 | mm | 0.0149 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, number of
  surfaces.
- **Doubtful value** `f_element2` (calculated -19.6123): printed -19.392, table gives -19.612 (about
  1% apart; weak element, rounded data).
- **Doubtful value** `f_element4` (calculated -17.2158): printed -17.06, table gives -17.216 (about
  1% apart; weak element, rounded data).

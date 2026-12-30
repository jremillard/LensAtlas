# Miniature camera lens, 8 elements, 6.28 mm, f/1.67

- lens: US12775151B2/table-5
- source: US12775151B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.28
- f_number: 1.67
- half_field_deg: 42.64
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens
system". It has 8 elements and 16 aspheric surfaces. The focal length is 6.28 mm at f/1.67, with a
half field of 42.64 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.642 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.374 | 0.975 | 1.546 / 55.99 | element 1, asphere |
| 2 | 6.928 | 0.07 | air | asphere |
| 3 | 6.57 | 0.2 | 1.689 / 18.152 | element 2, asphere |
| 4 | 4.05 | 0.276 | air | stop, asphere |
| 5 | 6.002 | 0.406 | 1.546 / 55.99 | element 3, asphere |
| 6 | 10.77 | 0.412 | air | asphere |
| 7 | 145.752 | 0.257 | 1.689 / 18.152 | element 4, asphere |
| 8 | 20.114 | 0.162 | air | asphere |
| 9 | 53.454 | 0.356 | 1.571 / 37.403 | element 5, asphere |
| 10 | -26.68 | 0.558 | air | asphere |
| 11 | 7.24 | 0.3 | 1.571 / 37.403 | element 6, asphere |
| 12 | 7.572 | 0.461 | air | asphere |
| 13 | 3.449 | 0.496 | 1.571 / 37.403 | element 7, asphere |
| 14 | 6.527 | 0.75 | air | asphere |
| 15 | -192.161 | 0.43 | 1.537 / 55.735 | element 8, asphere |
| 16 | 2.627 | 0.122 | air | asphere |
| 17 | infinity | 0.11 | 1.519 / 64.197 |  |
| 18 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.435 | 2E-03 | 1.16E-02 | -3.18E-02 | 6.15E-02 | -8.3E-02 | 8.11E-02 | -5.82E-02 |
| 2 | 7.97 | -2.24E-02 | 4.16E-04 | 9.39E-02 | -2.69E-01 | 4.63E-01 | -5.6E-01 | 4.93E-01 |
| 3 | -5.26 | -4.49E-02 | 5.8E-02 | -4.51E-02 | 7.99E-02 | -2.05E-01 | 3.53E-01 | -4E-01 |
| 4 | -2.91 | -2.69E-02 | 2.79E-02 | 2.14E-02 | -5.95E-02 | -2.53E-02 | 2.59E-01 | -4.75E-01 |
| 5 | 13 | -2.18E-02 | -3.53E-02 | 3.52E-01 | -1.68E+00 | 4.88E+00 | -9.39E+00 | 1.25E+01 |
| 6 | 46.8 | -5.2E-03 | -9.4E-02 | 5.77E-01 | -2.33E+00 | 6.36E+00 | -1.21E+01 | 1.64E+01 |
| 7 | 0 | -2.48E-02 | -9.17E-02 | 4.5E-01 | -1.57E+00 | 3.73E+00 | -6.23E+00 | 7.48E+00 |
| 8 | 0 | -3.38E-02 | 1.91E-02 | -1.22E-01 | 3.97E-01 | -8.57E-01 | 1.28E+00 | -1.37E+00 |
| 9 | 99 | -3.13E-02 | 1.32E-02 | -3.51E-02 | 8.31E-02 | -1.29E-01 | 1.36E-01 | -1.02E-01 |
| 10 | -80.2 | -3.37E-02 | -9.32E-03 | 6.18E-02 | -1.59E-01 | 2.44E-01 | -2.43E-01 | 1.64E-01 |
| 11 | 0 | -4.31E-02 | 4.85E-02 | -7.34E-02 | 8.05E-02 | -7.02E-02 | 4.74E-02 | -2.42E-02 |
| 12 | -20.8 | -7.3E-02 | 9.66E-02 | -1.24E-01 | 1.18E-01 | -8.32E-02 | 4.28E-02 | -1.61E-02 |
| 13 | -24.9 | -6.35E-03 | -2.33E-02 | 3.1E-02 | -3.09E-02 | 1.91E-02 | -7.72E-03 | 2.1E-03 |
| 14 | -72.3 | -2.66E-02 | 7.01E-03 | 4.08E-03 | -1.19E-02 | 9.2E-03 | -4.09E-03 | 1.21E-03 |
| 15 | 99 | -2.12E-01 | 1.43E-01 | -6.56E-02 | 2.02E-02 | -4.24E-03 | 6.28E-04 | -6.76E-05 |
| 16 | -17.3 | -1.1E-01 | 7.1E-02 | -3.11E-02 | 9.53E-03 | -2.09E-03 | 3.33E-04 | -3.94E-05 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 3.08E-02 | -1.19E-02 | 3.32E-03 | -6.45E-04 | 8.26E-05 | -6.24E-06 | 2.1E-07 |
| 2 | -3.19E-01 | 1.5E-01 | -5.1E-02 | 1.21E-02 | -1.92E-03 | 1.81E-04 | -7.72E-06 |
| 3 | 3.12E-01 | -1.72E-01 | 6.64E-02 | -1.77E-02 | 3.09E-03 | -3.19E-04 | 1.46E-05 |
| 4 | 4.92E-01 | -3.31E-01 | 1.49E-01 | -4.47E-02 | 8.55E-03 | -9.37E-04 | 4.46E-05 |
| 5 | -1.18E+01 | 7.97E+00 | -3.82E+00 | 1.27E+00 | -2.78E-01 | 3.62E-02 | -2.12E-03 |
| 6 | -1.61E+01 | 1.14E+01 | -5.8E+00 | 2.06E+00 | -4.87E-01 | 6.86E-02 | -4.36E-03 |
| 7 | -6.53E+00 | 4.16E+00 | -1.91E+00 | 6.19E-01 | -1.34E-01 | 1.75E-02 | -1.05E-03 |
| 8 | 1.05E+00 | -5.84E-01 | 2.31E-01 | -6.36E-02 | 1.15E-02 | -1.23E-03 | 5.91E-05 |
| 9 | 5.58E-02 | -2.18E-02 | 6E-03 | -1.13E-03 | 1.37E-04 | -9.66E-06 | 3.02E-07 |
| 10 | -7.73E-02 | 2.57E-02 | -5.97E-03 | 9.5E-04 | -9.85E-05 | 6E-06 | -1.62E-07 |
| 11 | 9.25E-03 | -2.58E-03 | 5.15E-04 | -7.11E-05 | 6.4E-06 | -3.37E-07 | 7.86E-09 |
| 12 | 4.37E-03 | -8.57E-04 | 1.19E-04 | -1.14E-05 | 7.11E-07 | -2.62E-08 | 4.29E-10 |
| 13 | -3.91E-04 | 4.96E-05 | -4.19E-06 | 2.22E-07 | -6.46E-09 | 6.12E-11 | 7.71E-13 |
| 14 | -2.51E-04 | 3.68E-05 | -3.82E-06 | 2.74E-07 | -1.3E-08 | 3.62E-10 | -4.55E-12 |
| 15 | 5.36E-06 | -3.13E-07 | 1.34E-08 | -4.07E-10 | 8.36E-12 | -1.04E-13 | 5.97E-16 |
| 16 | 3.47E-06 | -2.28E-07 | 1.09E-08 | -3.73E-10 | 8.57E-12 | -1.18E-13 | 7.39E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.28 | mm | 0.0251 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.1451 | mm | 0.0492 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.84 | mm | 0.127 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24.0928 | mm | 0.193 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -33.8866 | mm | 0.271 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 31.2333 | mm | 0.25 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 217.664 | mm | 1.74 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 12.1093 | mm | 0.0969 | printed | TABLE-US-00005 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -4.8207 | mm | 0.0386 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 0.9821 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.642 deg | 6 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, distance to the image.
- **Doubtful value** `bf` (calculated 0.966061): printed BFL 0.9821 is the sum of the gaps up to the
  imaging plane (including the S19 offset 0.02), not the paraxial focus.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. The
  aspheric terms are printed with few digits, and rounding alone can cause this.
- Index: the patent calls the index Nd, but 4 of the 5 materials are known glasses or plastics that
  have this index at the e line (546.1 nm), and none fits the d line. For example, 1.519 is the
  glass or plastic with 1.51680 at the d line. So the line named in the patent is probably wrong. It
  is kept here as printed.

# Miniature camera lens, 7 elements, 4.1 mm, f/1.67

- lens: US11249280B2/example-13
- source: US11249280B2
- example: Example 13, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 1.67
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.1 mm at f/1.67, with a
half field of 40.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.782893 | 0.704778 | 1.5441 / 56.1138 | element 1, asphere |
| 2 | 10.92187 | 0.1 | air | stop, asphere |
| 3 | 7.583649 | 0.22 | 1.6612 / 20.3532 | element 2, asphere |
| 4 | 3.033178 | 0.30485 | air | asphere |
| 5 | 6.242392 | 0.451648 | 1.5441 / 56.1138 | element 3, asphere |
| 6 | 14.50542 | 0.217837 | air | asphere |
| 7 | 10.85441 | 0.292985 | 1.5441 / 56.1138 | element 4, asphere |
| 8 | 21.62499 | 0.244924 | air | asphere |
| 9 | -3.38391 | 0.281835 | 1.6612 / 20.3532 | element 5, asphere |
| 10 | -2.86511 | 0.1 | air | asphere |
| 11 | 33.58577 | 0.586991 | 1.5441 / 56.1138 | element 6, asphere |
| 12 | -2.16115 | 0.361746 | air | asphere |
| 13 | -5.18033 | 0.32 | 1.5441 / 56.1138 | element 7, asphere |
| 14 | 1.65 | 0.152408 | air | asphere |
| 15 | infinity | 0.11 | 1.5183 / 64.1664 |  |
| 16 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.8428 | 7.1E-03 | 7.69E-02 | -2.159E-01 | 3.706E-01 | -3.764E-01 | 2.225E-01 | -7.02E-02 |
| 2 | 23.94 | -3.5E-02 | 3.69E-02 | -1.59E-02 | 1.1E-03 | -2.17E-02 | 3.38E-02 | -1.83E-02 |
| 3 | -0.7299 | -9.68E-02 | 1.436E-01 | -1.236E-01 | 7.58E-02 | -3.8E-02 | 2.58E-02 | -1.34E-02 |
| 4 | -0.805 | -5.67E-02 | 3.7E-03 | 4.377E-01 | -1.2985E+00 | 1.9916E+00 | -1.7112E+00 | 7.871E-01 |
| 5 | 0 | -5.94E-02 | 8.05E-02 | -3.116E-01 | 5.862E-01 | -6.888E-01 | 4.848E-01 | -1.847E-01 |
| 6 | 0 | -7.96E-02 | 4.92E-02 | -1.363E-01 | 1.557E-01 | -1.354E-01 | 6.58E-02 | -1.01E-02 |
| 7 | 53.254 | -1.627E-01 | -9.04E-02 | 3.621E-01 | -7.622E-01 | 9.21E-01 | -6.509E-01 | 2.496E-01 |
| 8 | -99 | -9.06E-02 | -2.132E-01 | 4.899E-01 | -7.712E-01 | 8.152E-01 | -4.991E-01 | 1.581E-01 |
| 9 | -62.683 | -6.74E-02 | 1.744E-01 | -4.494E-01 | 5.071E-01 | -2.897E-01 | 8.56E-02 | -1.21E-02 |
| 10 | -0.2348 | 1.907E-01 | -2.275E-01 | 1.051E-01 | -1.54E-02 | -3E-03 | 1.3E-03 | -1E-04 |
| 11 | -99 | 1.619E-01 | -2.076E-01 | 1.398E-01 | -6.74E-02 | 2.02E-02 | -3.4E-03 | 3E-04 |
| 12 | -4.0611 | 1.384E-01 | -1.115E-01 | 5.43E-02 | -1.88E-02 | 4.4E-03 | -6E-04 | 5E-05 |
| 13 | -1.1327 | -9.36E-02 | -5.32E-02 | 6.97E-02 | -2.72E-02 | 5.6E-03 | -7E-04 | 4E-05 |
| 14 | -1.172 | -2.591E-01 | 1.54E-01 | -7.38E-02 | 2.66E-02 | -6.7E-03 | 1.1E-03 | -1E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 8.9E-03 | 0 |
| 2 | 3.2E-03 | 0 |
| 3 | 2.6E-03 | 0 |
| 4 | -1.5E-01 | 0 |
| 5 | 2.97E-02 | 0 |
| 6 | -1.7E-03 | 0 |
| 7 | -3.98E-02 | 0 |
| 8 | -1.99E-02 | 0 |
| 9 | 6E-04 | 0 |
| 10 | 6E-06 | 0 |
| 11 | -1E-05 | 0 |
| 12 | -2E-06 | 0 |
| 13 | -1E-06 | 0 |
| 14 | 7E-06 | -2E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.799 | mm | 0.0304 | printed | TABLE-US-00025 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.729 | mm | 0.0618 | printed | TABLE-US-00025 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.693 | mm | 0.158 | printed | TABLE-US-00025 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 39.54 | mm | 0.316 | printed | TABLE-US-00025 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 23.018 | mm | 0.184 | printed | TABLE-US-00025 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.741 | mm | 0.0299 | printed | TABLE-US-00025 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.251 | mm | 0.018 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.1 deg | 3.535 | mm | 0.0707 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful value** `f_element2` (calculated -7.79517): printed f2 does not follow from printed
  index 1.6612 (about 1.667 would give it).
- **Doubtful value** `f_element5` (calculated 23.2388): same index on element 5.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.

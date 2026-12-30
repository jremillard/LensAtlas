# Miniature camera lens, 7 elements, 6.826 mm, f/1

- lens: US11237367B2/embodiment-1
- source: US11237367B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.826
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solution Pte. Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 6.826 mm at f/1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.532 | 0.974 | 1.545 / 55.81 | element 1, asphere |
| 2 | 11.843 | 0.061 | air | asphere |
| 3 | 9.952 | 0.24 | 1.67 / 19.39 | element 2, asphere |
| 4 | 4.479 | 0.544 | air | asphere |
| 5 | 11.239 | 0.304 | 1.67 / 19.39 | element 3, asphere |
| 6 | 10.676 | 0.314 | air | asphere |
| 7 | -246.68 | 0.67 | 1.545 / 55.81 | element 4, asphere |
| 8 | -13.166 | 0.696 | air | asphere |
| 9 | 6.601 | 0.429 | 1.5661 / 37.71 | element 5, asphere |
| 10 | 3.919 | 0.326 | air | asphere |
| 11 | 3.175 | 0.652 | 1.545 / 55.81 | element 6, asphere |
| 12 | 12.287 | 1.049 | air | asphere |
| 13 | -15.991 | 0.554 | 1.5346 / 55.69 | element 7, asphere |
| 14 | 4.046 | 0.305 | air | asphere |
| 15 | infinity | 0.21 | 1.5163 / 64.14 |  |
| 16 | infinity | 0.571 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 6.599E-05 | 2.4823E-03 | -3.9367E-03 | 4.4393E-03 | -3.1783E-03 |
| 2 | 0 | 2.459E-03 | -7.8167E-03 | 1.8427E-02 | -2.321E-02 | 1.7354E-02 |
| 3 | 0 | 8.8981E-03 | -5.8969E-03 | 2.0114E-02 | -3.076E-02 | 2.6749E-02 |
| 4 | 0 | 1.2363E-02 | 3.978E-03 | 3.7016E-03 | -1.4547E-02 | 1.9928E-02 |
| 5 | 0 | -1.8442E-02 | 4.8147E-03 | -1.4126E-02 | 2.1495E-02 | -1.8953E-02 |
| 6 | 0 | -2.0658E-02 | 6.7006E-03 | -1.5256E-02 | 1.7893E-02 | -1.2589E-02 |
| 7 | 0 | -1.2383E-02 | -1.4026E-03 | -3.6404E-03 | 4.2326E-03 | -3.7801E-03 |
| 8 | 0 | -1.446E-02 | -4.5483E-04 | -3.8804E-04 | -3.1666E-04 | 1.4553E-04 |
| 9 | 0 | -4.7461E-02 | 2.5599E-02 | -1.1604E-02 | 3.3781E-03 | -6.6821E-04 |
| 10 | 0 | -8.1306E-02 | 3.4604E-02 | -1.1865E-02 | 2.7575E-03 | -4.193E-04 |
| 11 | -0.73433 | -2.7797E-02 | -1.2483E-04 | 1.4986E-03 | -8.0887E-04 | 1.9505E-04 |
| 12 | 0 | 1.5454E-02 | -1.1223E-02 | 3.2543E-03 | -7.656E-04 | 1.2743E-04 |
| 13 | 0 | -5.1183E-02 | 7.7242E-03 | -7.1641E-04 | 9.3919E-05 | -1.1687E-05 |
| 14 | -0.30619 | -5.087E-02 | 1.0055E-02 | -1.89E+00 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.826 | mm | 0.0273 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.

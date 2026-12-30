# Miniature camera lens, 6 elements, 3.657 mm, f/1.76

- lens: US11347032B2/embodiment-2
- source: US11347032B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.657
- f_number: 1.76
- half_field_deg: 38.255
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ACC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.657 mm at f/1.76, with a half field
of 38.255 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.476 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.255 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.314 | 0.805 | 1.5439 / 55.9 | element 1, asphere |
| 2 | 2.848 | 0.056 | air | asphere |
| 3 | 4.591 | 0.225 | 1.6607 / 20.36 | element 2, asphere |
| 4 | 4.116 | 0.233 | air | asphere |
| 5 | 73.157 | 0.21 | 1.5439 / 55.9 | element 3, asphere |
| 6 | 10.146 | 0.124 | air | asphere |
| 7 | 5.299 | 0.28 | 1.6349 / 23.9 | element 4, asphere |
| 8 | 6.044 | 0.357 | air | asphere |
| 9 | 5.287 | 0.56 | 1.5439 / 55.9 | element 5, asphere |
| 10 | -1.371 | 0.047 | air | asphere |
| 11 | -4.612 | 0.297 | 1.5348 / 55.71 | element 6, asphere |
| 12 | 1.122 | 0.2 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.576 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.27253 | -2.8494E-04 | 1.0318E-01 | -3.8641E-01 | 8.8074E-01 | -1.1033E+00 | 7.2812E-01 | -2.0135E-01 |
| 2 | 7.16 | -1.9397E-01 | -2.2936E-02 | -4.4896E-01 | 1.9565E+00 | -3.2834E+00 | 2.6209E+00 | -8.9118E-01 |
| 3 | -7.4692 | -1.795E-01 | -2.8475E-02 | 2.2423E-01 | 8.743E-01 | -2.5627E+00 | 2.5556E+00 | -9.2178E-01 |
| 4 | 18.992 | -1.0107E-01 | 1.6629E-01 | -7.483E-01 | 4.4805E+00 | -1.0891E+01 | 1.2218E+01 | -5.127E+00 |
| 5 | 99 | -2.2392E-01 | 1.0236E+00 | -6.5259E+00 | 2.1718E+01 | -4.1542E+01 | 4.222E+01 | -1.7467E+01 |
| 6 | 68.304 | -4.247E-01 | 1.7356E+00 | -6.5197E+00 | 1.4537E+01 | -1.9704E+01 | 1.4823E+01 | -4.5937E+00 |
| 7 | -25.218 | -4.8506E-01 | 1.2834E+00 | -2.9604E+00 | 4.6948E+00 | -4.9364E+00 | 3.0383E+00 | -8.0873E-01 |
| 8 | -9.1529 | -3.8622E-01 | 5.2909E-01 | -6.2478E-01 | 5.4076E-01 | -2.6004E-01 | 5.4298E-02 | -2.6649E-03 |
| 9 | -68.499 | 3.2494E-02 | -1.7306E-01 | -9.4959E-02 | 2.689E-01 | -2.1207E-01 | 7.9395E-02 | -1.1399E-02 |
| 10 | -12.424 | 4.4574E-01 | -6.5723E-01 | 3.9253E-01 | -1.3057E-01 | 2.4344E-02 | -2.2258E-03 | 6.9115E-05 |
| 11 | 1.6038 | 7.5015E-02 | -1.9852E-01 | 1.3961E-01 | -4.6043E-02 | 8.1563E-03 | -7.4978E-04 | 2.7948E-05 |
| 12 | -11.915 | -1.7198E-01 | 1.0182E-01 | -3.9318E-02 | 9.241E-03 | -1.464E-03 | 1.5788E-04 | -8.2418E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.657 | mm | 0.0146 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** `f` (calculated 3.677). The printed focal lengths of the single elements are
  all 0.2 to 0.9 % shorter than the table gives at the d line, as for green light.

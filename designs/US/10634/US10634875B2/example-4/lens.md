# Miniature camera lens, 6 elements, 3.81 mm, f/1.94

- lens: US10634875B2/example-4
- source: US10634875B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 1.94
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SHARP KABUSHIKI KAISHA from the patent "Imaging lens". It has 6 elements
and 11 aspheric surfaces. The focal length is 3.81 mm at f/1.94, with a half field of 41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3391 | air | stop |
| 2 | 1.4 | 0.5847 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 5.8404 | 0.0556 | air | asphere |
| 4 | 57.1297 | 0.22 | 1.6503 / 21.54 | element 2, asphere |
| 5 | 4.734 | 0.3016 | air | asphere |
| 6 | 7.3135 | 0.3064 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 13.035 | 0.464 | air | asphere |
| 8 | -2.8935 | 0.4602 | 1.5443 / 55.86 | element 4, asphere |
| 9 | -0.9009 | 0.0398 | air | asphere |
| 10 | -38.7214 | 0.4601 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.1651 | 0.2983 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.7393 | air |  |
| 14 | -6.3012 | 0.34 | 1.5348 / 55.66 | element 6, asphere |
| 15 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.7735858 | 7.820558E-03 | 1.013161E-01 | -1.282611E-01 | -8.881009E-02 | 3.774228E-01 | -3.856298E-01 | 1.125468E-01 |
| 3 | 0 | -1.806918E-01 | 4.280997E-01 | -8.956432E-01 | 1.1098E+00 | -7.74074E-01 | 2.157429E-01 | -2.486641E-08 |
| 4 | 0 | -1.45835E-01 | 6.622666E-01 | -1.290469E+00 | 1.655731E+00 | -1.131347E+00 | 3.293624E-01 | 7.69774E-03 |
| 5 | 22.86363 | -2.772016E-02 | 3.087291E-01 | 1.466159E-01 | -2.441146E+00 | 5.982576E+00 | -6.25538E+00 | 2.557918E+00 |
| 6 | 51.21546 | -1.554182E-01 | -1.379971E-01 | 8.967375E-01 | -3.630127E+00 | 7.114816E+00 | -7.1596E+00 | 2.953821E+00 |
| 7 | 0 | -1.597621E-01 | 3.463652E-01 | -1.279605E+00 | 2.173426E+00 | -2.023319E+00 | 8.554315E-01 | -7.526724E-02 |
| 8 | 0 | -8.52889E-02 | 4.318799E-01 | -1.022763E+00 | 1.359675E+00 | -1.088157E+00 | 4.568466E-01 | -7.496076E-02 |
| 9 | -4.031063 | -5.194201E-02 | 5.989102E-02 | -1.097012E-01 | 1.501986E-01 | -8.980227E-02 | 2.40795E-02 | -2.418133E-03 |
| 10 | 0 | -3.089781E-03 | -1.511573E-01 | 1.321732E-01 | -5.079135E-02 | 1.038107E-02 | -1.101947E-03 | 4.782552E-05 |
| 11 | -9.102865 | -7.087347E-02 | 2.067839E-02 | -5.760803E-03 | 1.132306E-03 | -1.551464E-04 | 1.02513E-05 | 0 |
| 14 | 0 | 2.364875E-02 | -2.96867E-03 | 1.318979E-04 | 6.8351E-06 | -7.856288E-07 | 1.824627E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.5 deg | 3.43 | mm | 0.0686 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

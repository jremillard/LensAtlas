# Miniature camera lens, 6 elements, 3.86 mm, f/1.72

- lens: US9507126B2/embodiment-8
- source: US9507126B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 1.72
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 3.86 mm at f/1.72, with a half field of 41.1 degrees.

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
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.132 | air | stop |
| 2 | 3.247 | 0.517 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.01 | 0.147 | air | asphere |
| 4 | 1.464 | 0.255 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.543 | 0.21 | air | asphere |
| 6 | 5.557 | 1.175 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.143 | 0.21 | air | asphere |
| 8 | -1.078 | 0.689 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.958 | 0.05 | air | asphere |
| 10 | 2.343 | 0.931 | 1.544 / 55.9 | element 5, asphere |
| 11 | 6.506 | 0.089 | air | asphere |
| 12 | 1.046 | 0.414 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.923 | 1 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.4674 | -9.1022E-03 | -1.2258E-02 | 6.0037E-03 | -7.217E-03 | 5.1849E-04 | -5.0511E-04 | 0 |
| 3 | -75.978 | -4.9171E-02 | -2.8958E-02 | 4.2349E-02 | -4.827E-02 | 2.1462E-02 | -3.4142E-03 | 0 |
| 4 | -10.679 | 7.9086E-02 | -3.4458E-01 | 3.6304E-01 | -2.4519E-01 | 9.0216E-02 | -1.35E-02 | 0 |
| 5 | -8.4885 | 1.145E-01 | -3.1604E-01 | 3.3422E-01 | -2.1596E-01 | 6.4798E-02 | -7.104E-03 | 0 |
| 6 | -40.891 | 1.0609E-02 | -3.5046E-02 | 4.47E-02 | -2.4152E-02 | -1.0138E-02 | 5.3198E-03 | 0 |
| 7 | -1.4297 | -5.6803E-02 | 2.2621E-02 | -2.9164E-02 | 1.1846E-02 | 2.5045E-04 | -1.0165E-03 | 1.658E-04 |
| 8 | -0.95093 | 6.3511E-02 | 4.9946E-03 | -4.9633E-02 | 3.369E-02 | -7.4777E-03 | 4.8543E-04 | 0 |
| 9 | -10.448 | -7.403E-02 | 4.8369E-02 | -2.8593E-02 | 1.1737E-02 | -2.5603E-03 | 2.409E-04 | 0 |
| 10 | -2.6083 | 1.2954E-02 | -2.0207E-02 | 8.1548E-03 | -3.0324E-03 | 5.6558E-04 | -3.6732E-05 | 0 |
| 11 | -46.897 | 9.7065E-02 | -4.3129E-02 | 8.9991E-03 | -1.0508E-03 | 6.9145E-05 | -2.2239E-06 | 0 |
| 12 | -1.0721 | -1.9274E-01 | 3.7674E-02 | -3.0942E-03 | 3.2262E-04 | -9.481E-05 | 1.3064E-05 | -6.2291E-07 |
| 13 | -1.0634 | -2.3406E-01 | 7.5334E-02 | -1.7769E-02 | 2.9066E-03 | -2.9245E-04 | 1.5819E-05 | -3.4887E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 25.32 | mm | 0.203 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 24.58 | mm | 0.197 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.1 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.24 | mm | 0.0499 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 75.61 | mm | 0.605 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated 77.6172): nearly powerless element (printed 75.61,
  calc 77.62); rounding of the printed radii accounts for it.

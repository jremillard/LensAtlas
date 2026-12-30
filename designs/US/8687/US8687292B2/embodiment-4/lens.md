# Miniature camera lens, 6 elements, 3.42 mm, f/2.35

- lens: US8687292B2/embodiment-4
- source: US8687292B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.42
- f_number: 2.35
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image system lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.42 mm at f/2.35, with a half field
of 39.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.095 | 0.227 | 1.633 / 23.4 | element 1, asphere |
| 2 | 1.453 | 0.195 | air | asphere |
| 3 | infinity | -0.131 | air | stop |
| 4 | 1.296 | 0.441 | 1.544 / 55.9 | element 2, asphere |
| 5 | 11.56 | 0.26 | air | asphere |
| 6 | -27.789 | 0.412 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.699 | 0.244 | air | asphere |
| 8 | -0.802 | 0.284 | 1.634 / 23.8 | element 4, asphere |
| 9 | -1.725 | 0.03 | air | asphere |
| 10 | 1.609 | 0.35 | 1.544 / 55.9 | element 5, asphere |
| 11 | 5.126 | 0.239 | air | asphere |
| 12 | 2.289 | 1.17 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.818 | 0.492 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.382 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.9507 | -1.1293E-01 | 2.8449E-01 | -4.6548E-01 | 3.651E-01 | -1.5706E-01 | 0 | 0 |
| 2 | -8.6503 | -1.2445E-01 | 9.4021E-01 | -1.9379E+00 | 2.0158E+00 | -7.8278E-01 | 0 | 0 |
| 4 | -5.1197 | -1.7413E-01 | 7.9717E-01 | -1.6134E+00 | 1.5677E+00 | -4.4901E-01 | 0 | 0 |
| 5 | 0 | -1.8964E-01 | -1.216E-01 | 2.851E-01 | -3.3838E-01 | -1.0314E-01 | 6.573E-01 | 0 |
| 6 | 0 | -2.566E-01 | -8.5578E-02 | -1.6372E-01 | 3.6027E-01 | 2.4226E-01 | -3.0268E-01 | 0 |
| 7 | -10.237 | -2.611E-01 | -9.516E-02 | -2.1757E-02 | 2.6441E-01 | -9.4393E-02 | -4.5524E-02 | 0 |
| 8 | -2.5822 | -3.3405E-01 | 1.3688E-01 | 4.9723E-01 | -6.8533E-01 | 5.3047E-01 | -1.828E-01 | 0 |
| 9 | -0.065846 | -2.8652E-01 | 3.2868E-01 | 1.2654E-02 | -1.1047E-01 | 4.3996E-02 | 1.374E-02 | 0 |
| 10 | -9.7922 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -20 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -2.3875 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.42 | mm | 0.0137 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

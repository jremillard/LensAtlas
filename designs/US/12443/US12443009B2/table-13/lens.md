# Miniature camera lens, 8 elements, 7.23 mm

- lens: US12443009B2/table-13
- source: US12443009B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.23
- half_field_deg: 43.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 8 elements and 16 aspheric surfaces. The focal length is 7.23 mm, with a half field
of 43.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 43.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.637 | 0.888 | 1.544 / 56.0 | element 1, asphere |
| 2 | 9.026 | 0.025 | air | asphere |
| 3 | 4.387 | 0.22 | 1.680 / 18.2 | element 2, asphere |
| 4 | 3.027 | 0.231 | air | asphere |
| 5 | 6.457 | 0.476 | 1.535 / 55.7 | element 3, asphere |
| 6 | 14.404 | 0.469 | air | asphere |
| 7 | 171.706 | 0.279 | 1.680 / 18.2 | element 4, asphere |
| 8 | 268.619 | 0.124 | air | asphere |
| 9 | -8.033 | 0.3 | 1.535 / 55.7 | element 5, asphere |
| 10 | -9.250 | 0.528 | air | asphere |
| 11 | 12.712 | 0.34 | 1.614 / 25.9 | element 6, asphere |
| 12 | 7.018 | 0.335 | air | asphere |
| 13 | 6.037 | 0.45 | 1.567 / 37.4 | element 7, asphere |
| 14 | -40.147 | 1.376 | air | asphere |
| 15 | -26.801 | 0.592 | 1.535 / 55.7 | element 8, asphere |
| 16 | 3.295 | 0.3 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 18 | infinity | 0.778 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.949 | 1.594E-02 | -5.401E-02 | 1.748E-01 | -3.525E-01 | 4.789E-01 | -4.585E-01 | 3.176E-01 | -1.611E-01 | 5.98E-02 | -1.606E-02 | 3.031E-03 | -3.81E-04 | 2.861E-05 | -9.699E-07 |
| 2 | 20.988 | -2.623E-03 | -5.272E-02 | 2.73E-01 | -7.088E-01 | 1.176E+00 | -1.343E+00 | 1.092E+00 | -6.434E-01 | 2.754E-01 | -8.487E-02 | 1.835E-02 | -2.643E-03 | 2.277E-04 | -8.875E-06 |
| 3 | -20.519 | -1.16E-03 | -2.205E-02 | 1.237E-01 | -2.739E-01 | 3.608E-01 | -3.013E-01 | 1.546E-01 | -3.837E-02 | -5.495E-03 | 8.155E-03 | -3.082E-03 | 6.208E-04 | -6.757E-05 | 3.139E-06 |
| 4 | -5.487 | -3.004E-03 | -3.842E-02 | 2.037E-01 | -5.267E-01 | 8.802E-01 | -1.01E+00 | 8.211E-01 | -4.817E-01 | 2.057E-01 | -6.381E-02 | 1.413E-02 | -2.138E-03 | 1.995E-04 | -8.688E-06 |
| 5 | 4.218 | -1.615E-02 | 1.097E-01 | -4.327E-01 | 1.154E+00 | -2.139E+00 | 2.887E+00 | -2.893E+00 | 2.162E+00 | -1.198E+00 | 4.834E-01 | -1.376E-01 | 2.615E-02 | -2.971E-03 | 1.524E-04 |
| 6 | -1.339 | 8.864E-03 | -2.314E-02 | -7.615E-02 | 8.74E-01 | -3.259E+00 | 7.146E+00 | -1.038E+01 | 1.045E+01 | -7.42E+00 | 3.703E+00 | -1.272E+00 | 2.866E-01 | -3.809E-02 | 2.264E-03 |
| 7 | -86.054 | 7.941E-03 | -3.115E-01 | 1.746E+00 | -6.578E+00 | 1.681E+01 | -2.993E+01 | 3.792E+01 | -3.458E+01 | 2.274E+01 | -1.068E+01 | 3.494E+00 | -7.555E-01 | 9.706E-02 | -5.609E-03 |
| 8 | -99 | 6.929E-03 | -9.079E-02 | 2.04E-01 | -4.053E-01 | 6.445E-01 | -7.777E-01 | 6.884E-01 | -4.38E-01 | 1.976E-01 | -6.212E-02 | 1.318E-02 | -1.78E-03 | 1.355E-04 | -4.297E-06 |
| 9 | 4.264 | 3.749E-02 | -1.025E-01 | 2.278E-01 | -4.386E-01 | 6.43E-01 | -6.891E-01 | 5.317E-01 | -2.922E-01 | 1.132E-01 | -3.032E-02 | 5.43E-03 | -6.094E-04 | 3.755E-05 | -9.066E-07 |
| 10 | 9.184 | 4.177E-03 | -1.901E-03 | -4.981E-02 | 1.25E-01 | -1.614E-01 | 1.31E-01 | -7.149E-02 | 2.7E-02 | -7.135E-03 | 1.314E-03 | -1.649E-04 | 1.345E-05 | -6.411E-07 | 1.357E-08 |
| 11 | -11.87 | -2.364E-02 | -8.963E-02 | 2.721E-01 | -4.77E-01 | 5.524E-01 | -4.445E-01 | 2.55E-01 | -1.057E-01 | 3.169E-02 | -6.808E-03 | 1.02E-03 | -1.011E-04 | 5.954E-06 | -1.575E-07 |
| 12 | 2.834 | -5.703E-02 | -1.635E-02 | 7.419E-02 | -1.212E-01 | 1.228E-01 | -8.35E-02 | 3.944E-02 | -1.32E-02 | 3.146E-03 | -5.298E-04 | 6.15E-05 | -4.678E-06 | 2.098E-07 | -4.202E-09 |
| 13 | 2.319 | -2.272E-02 | -2.443E-03 | 7.677E-03 | -1.798E-02 | 1.686E-02 | -9.047E-03 | 3.19E-03 | -7.834E-04 | 1.367E-04 | -1.688E-05 | 1.441E-06 | -8.084E-08 | 2.679E-09 | -3.973E-11 |
| 14 | 83.418 | 3.968E-03 | 4.768E-03 | -7.204E-03 | 2.347E-04 | 2.149E-03 | -1.238E-03 | 3.725E-04 | -7.245E-05 | 9.725E-06 | -9.163E-07 | 5.979E-08 | -2.58E-09 | 6.629E-11 | -7.686E-13 |
| 15 | 2.941 | -9.212E-02 | 4.983E-02 | -2.066E-02 | 5.839E-03 | -1.112E-03 | 1.476E-04 | -1.403E-05 | 9.696E-07 | -4.886E-08 | 1.779E-09 | -4.556E-11 | 7.794E-13 | -7.994E-15 | 3.719E-17 |
| 16 | -11.316 | -6.56E-02 | 3.409E-02 | -1.252E-02 | 3.148E-03 | -5.592E-04 | 7.19E-05 | -6.788E-06 | 4.727E-07 | -2.418E-08 | 8.951E-10 | -2.331E-11 | 4.048E-13 | -4.204E-15 | 1.975E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.23 | mm | 0.0289 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.

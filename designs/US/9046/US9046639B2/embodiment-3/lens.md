# Miniature camera lens, 5 elements, 2.003 mm, f/2

- lens: US9046639B2/embodiment-3
- source: US9046639B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.003
- f_number: 2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Slim lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.003 mm at f/2, with a half field
of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.54694 | 0.23 | 1.544 / 56.1 | element 1, asphere |
| 2 | 1.40693 | 0.519 | air | asphere |
| 3 | 1.06534 | 0.433 | 1.544 / 56.1 | element 2, asphere |
| 4 | 9.21641 | 0.035 | air | asphere |
| 5 | infinity | 0.333 | air | stop |
| 6 | -3.55382 | 0.251 | 1.614 / 25.6 | element 3, asphere |
| 7 | 2.07094 | 0.05 | air | asphere |
| 8 | 4.18838 | 0.957 | 1.544 / 56.1 | element 4, asphere |
| 9 | -0.54457 | 0.05 | air | asphere |
| 10 | 1.42506 | 0.303 | 1.544 / 56.1 | element 5, asphere |
| 11 | 0.46881 | 0.443 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.1 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.78726 | 1.55463E-01 | -1.73329E-03 | 9.27205E-02 | -9.8807E-02 | -2.16276E-02 | 2.0749E-01 | -1.28509E-01 |
| 2 | 0 | 1.54048E-01 | 1.24746E-01 | 3.0923E-01 | -1.69113E-01 | 8.92526E-02 | 6.25875E-01 | 1.35023E+00 |
| 3 | 0 | -1.21549E-02 | 2.76236E-01 | -3.56946E-01 | 1.45128E-01 | 3.41062E+00 | -1.28476E+00 | -4.81488E+00 |
| 4 | 0 | -1.33303E-01 | -1.62327E-01 | 7.6253E-01 | 1.39438E-01 | -5.65425E-01 | -4.44073E+00 | -6.4584E-01 |
| 6 | 0 | -1.13877E+00 | 1.25317E+00 | -5.60963E+00 | 6.22852E+00 | 3.61692E-01 | 3.13013E+00 | -1.58289E+00 |
| 7 | -42.1804 | -3.69536E-01 | 2.53696E-01 | -9.38471E-02 | -1.91917E-02 | 3.34054E-01 | 3.38996E-01 | -7.04954E-01 |
| 8 | 0 | -1.16794E-01 | 7.3989E-02 | 2.17623E-01 | -1.05776E-01 | -1.1115E-01 | 9.74665E-02 | -1.60674E-02 |
| 9 | -3.55858 | -4.04259E-01 | 3.74833E-01 | -1.61306E-01 | 8.78373E-03 | 1.33317E-01 | 6.5322E-02 | -7.07647E-02 |
| 10 | -7.1584 | -2.06369E-01 | 1.0042E-01 | -4.71107E-03 | -2.23964E-02 | 2.6127E-03 | 5.17314E-03 | -1.26513E-03 |
| 11 | -4.15364 | -1.79927E-01 | 9.56212E-02 | -4.78103E-02 | 9.76658E-03 | 2.13109E-04 | -8.09542E-04 | 2.37813E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.00349 | mm | 0.00801 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -6.199968 | mm | 0.0496 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.166097 | mm | 0.0173 | printed | lens table of Embodiment 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 0.95069872 | mm | 0.00761 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface with power |  | 1.253 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

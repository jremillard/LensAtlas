# Miniature camera lens, 6 elements, 3.4 mm, f/2.15

- lens: US8743482B1/embodiment-6
- source: US8743482B1
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- f_number: 2.15
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.4 mm at f/2.15, with a
half field of 39.6 degrees.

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
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.473 | 0.496 | 1.57 / 57 | element 1, asphere |
| 2 | 12.023 | 0.014 | air | asphere |
| 3 | infinity | 0.091 | air | stop |
| 4 | -4.202 | 0.22 | 1.64 / 23.3 | element 2, asphere |
| 5 | infinity | 0.256 | air | asphere |
| 6 | 4.056 | 0.298 | 1.544 / 55.9 | element 3, asphere |
| 7 | 3.489 | 0.162 | air | asphere |
| 8 | -13.804 | 0.594 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.748 | 0.267 | air | asphere |
| 10 | -1.07 | 0.25 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.485 | 0.163 | air | asphere |
| 12 | 2 | 0.814 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.159 | 0.476 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.056752 | -1.3891E-02 | 2.9066E-02 | -8.1949E-02 | -4.5365E-02 | 1.429E-01 | -1.7076E-01 | 0 |
| 2 | -7.1978 | -6.4029E-02 | 1.7833E-02 | -3.1141E-02 | -7.2141E-02 | 1.643E-02 | -9.5163E-03 | 0 |
| 4 | -20 | 1.545E-02 | 2.2601E-01 | -1.7647E-01 | -1.0925E-01 | 2.5649E-01 | -5.642E-02 | 0 |
| 5 | 0 | 6.359E-02 | 2.3489E-01 | -5.8441E-02 | -2.8601E-01 | 4.0457E-01 | -8.6851E-02 | 0 |
| 6 | -20 | -2.5836E-01 | 1.7883E-02 | -2.9011E-02 | -1.0404E-01 | 2.3414E-02 | 1.1755E-09 | 0 |
| 7 | -14.099 | -1.9789E-01 | 3.8731E-02 | -1.062E-01 | 1.3705E-02 | 2.1112E-02 | 1.1989E-09 | 0 |
| 8 | -1 | -9.3459E-02 | -2.6896E-03 | 2.6045E-02 | -6.3898E-02 | -3.9897E-02 | 1.7528E-01 | -9.3055E-02 |
| 9 | 0.75899 | -1.0648E-01 | 3.9869E-02 | 1.9864E-02 | 3.6402E-02 | -8.4106E-03 | -5.223E-03 | 1.2247E-03 |
| 10 | -4.124 | -1.0996E-01 | -1.6808E-01 | 2.728E-01 | -8.6053E-02 | -2.1499E-02 | 8.5553E-03 | 6.8936E-04 |
| 11 | -0.57572 | 6.7796E-02 | -6.8635E-02 | 2.9036E-02 | 1.5761E-02 | -4.4981E-03 | -4.6778E-03 | 1.4845E-03 |
| 12 | -20 | -2.0344E-01 | 9.3386E-02 | -5.8985E-02 | 3.2721E-02 | -1.006E-02 | 1.6064E-03 | -1.0665E-04 |
| 13 | -5.4494 | -7.5563E-02 | 3.3643E-02 | -1.2918E-02 | 3.5739E-03 | -6.595E-04 | 6.7368E-05 | -2.7394E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

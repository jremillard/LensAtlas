# Miniature camera lens, 6 elements, 3.61 mm, f/2.4

- lens: US8891183B2/embodiment-1
- source: US8891183B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.61
- f_number: 2.4
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
6 elements and 12 aspheric surfaces. The focal length is 3.61 mm at f/2.4, with a half field of 38.2
degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.342 | 0.324 | 1.544 / 55.9 | element 1, asphere |
| 2 | -940.62 | -0.019 | air | asphere |
| 3 | infinity | 0.059 | air | stop |
| 4 | 4.641 | 0.384 | 1.544 / 55.9 | element 2, asphere |
| 5 | -505.418 | 0.252 | air | asphere |
| 6 | -11.967 | 0.342 | 1.535 / 56.3 | element 3, asphere |
| 7 | -4.139 | 0.271 | air | asphere |
| 8 | -0.894 | 0.283 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.477 | 0.03 | air | asphere |
| 10 | 1.434 | 0.35 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.847 | 0.313 | air | asphere |
| 12 | 1.687 | 0.93 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.569 | 0.492 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.583 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.0793 | -5.7045E-02 | -2.0636E-03 | -5.1222E-02 | 3.3114E-02 | 2.9947E-02 | 0 | 0 |
| 2 | -20 | -2.9084E-01 | 7.1715E-01 | -1.3034E+00 | 1.3217E+00 | -4.9058E-01 | 0 | 0 |
| 4 | -4.1759 | -2.8735E-01 | 7.3227E-01 | -1.4795E+00 | 1.4482E+00 | -6.6599E-01 | 0 | 0 |
| 5 | 0 | -2.1301E-01 | -5.7416E-02 | 1.3737E-02 | -2.4556E-01 | 4.4447E-01 | -2.4219E-01 | 8.6055E-04 |
| 6 | 2.978 | -1.6309E-01 | -1.2119E-01 | 1.7507E-02 | 2.8645E-01 | -2.42E-01 | 1.1166E-01 | 9.7129E-06 |
| 7 | -0.85821 | -1.3767E-01 | -8.9367E-02 | 2.1547E-02 | 1.38E-01 | -1.8385E-01 | 1.1575E-01 | -1.1161E-05 |
| 8 | -3.3423 | -3.3833E-01 | 5.5427E-02 | 5.6004E-01 | -6.675E-01 | 4.46E-01 | -1.3678E-01 | 0 |
| 9 | 2.5122 | -3.1879E-01 | 3.0804E-01 | 1.3761E-02 | -8.9913E-02 | 9.1626E-02 | -3.0292E-02 | 0 |
| 10 | -8.7031 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -8.2524 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -2.9176 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.0144 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

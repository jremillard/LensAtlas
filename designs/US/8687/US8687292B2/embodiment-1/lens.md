# Miniature camera lens, 6 elements, 3.48 mm, f/2.35

- lens: US8687292B2/embodiment-1
- source: US8687292B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.48
- f_number: 2.35
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image system lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.48 mm at f/2.35, with a half field
of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.04 | 0.205 | 1.634 / 23.8 | element 1, asphere |
| 2 | 1.405 | 0.204 | air | asphere |
| 3 | infinity | -0.143 | air | stop |
| 4 | 1.338 | 0.452 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2824.909 | 0.32 | air | asphere |
| 6 | -8.719 | 0.401 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.662 | 0.235 | air | asphere |
| 8 | -0.884 | 0.25 | 1.634 / 23.8 | element 4, asphere |
| 9 | -1.808 | 0.03 | air | asphere |
| 10 | 1.667 | 0.35 | 1.544 / 55.9 | element 5, asphere |
| 11 | 4.749 | 0.222 | air | asphere |
| 12 | 2.043 | 1.148 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.743 | 0.492 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.435 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.16472 | -1.2919E-01 | 3.0549E-01 | -5.1378E-01 | 3.7786E-01 | -1.5706E-01 | 0 | 0 |
| 2 | -7.5791 | -1.3043E-01 | 8.9705E-01 | -1.8374E+00 | 1.8588E+00 | -7.8278E-01 | 0 | 0 |
| 4 | -4.8717 | -1.6992E-01 | 7.9677E-01 | -1.578E+00 | 1.5716E+00 | -4.4901E-01 | 0 | 0 |
| 5 | 0 | -1.5859E-01 | -7.0775E-02 | 2.379E-01 | -2.5295E-01 | -1.0314E-01 | 6.573E-01 | 0 |
| 6 | 0 | -2.687E-01 | -3.7395E-02 | -3.3031E-02 | 2.1918E-01 | 2.4226E-01 | -3.0268E-01 | 0 |
| 7 | 1.3127 | -2.7551E-01 | -7.6013E-02 | -1.8623E-02 | 2.6555E-01 | -9.4393E-02 | -4.5524E-02 | 0 |
| 8 | -2.9075 | -3.511E-01 | 1.0562E-01 | 5.0913E-01 | -6.7679E-01 | 5.3047E-01 | -1.828E-01 | 0 |
| 9 | 0.16868 | -3.0448E-01 | 3.3875E-01 | 1.9305E-02 | -1.2167E-01 | 4.7918E-02 | 1.3705E-02 | 0 |
| 10 | -9.2581 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -15.378 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -2.3992 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.48 | mm | 0.0139 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

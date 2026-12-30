# Miniature camera lens, 6 elements, 3.58 mm, f/2.25

- lens: US8687292B2/embodiment-2
- source: US8687292B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.58
- f_number: 2.25
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image system lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.58 mm at f/2.25, with a half field
of 38.2 degrees.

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
| 1 | 2.01 | 0.186 | 1.64 / 23.3 | element 1, asphere |
| 2 | 1.385 | 0.225 | air | asphere |
| 3 | infinity | -0.176 | air | stop |
| 4 | 1.362 | 0.484 | 1.544 / 55.9 | element 2, asphere |
| 5 | -29.18 | 0.386 | air | asphere |
| 6 | -6.974 | 0.319 | 1.544 / 55.9 | element 3, asphere |
| 7 | -6.587 | 0.207 | air | asphere |
| 8 | -1.056 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.056 | 0.03 | air | asphere |
| 10 | 1.619 | 0.33 | 1.544 / 55.9 | element 5, asphere |
| 11 | 4.536 | 0.328 | air | asphere |
| 12 | 2.204 | 1.064 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.615 | 0.45 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.24152 | -1.3645E-01 | 3.0178E-01 | -5.1267E-01 | 3.5517E-01 | -1.2227E-01 | 0 | 0 |
| 2 | -7.3574 | -1.3058E-01 | 8.9077E-01 | -1.8635E+00 | 1.7971E+00 | -7.1153E-01 | 0 | 0 |
| 4 | -4.8121 | -1.6634E-01 | 8.4419E-01 | -1.6205E+00 | 1.4741E+00 | -4.0218E-01 | 0 | 0 |
| 5 | 0 | -1.1428E-01 | -7.6876E-02 | 2.3489E-01 | -2.148E-01 | -1.3542E-01 | 4.7318E-01 | 0 |
| 6 | 0 | -2.81E-01 | -2.3605E-03 | -3.8961E-02 | 1.7937E-01 | 1.982E-01 | -2.4117E-01 | 0 |
| 7 | 3 | -3.1542E-01 | -4.7101E-02 | -7.3475E-03 | 2.6066E-01 | -1.0989E-01 | -3.313E-02 | 0 |
| 8 | -3.7723 | -3.3722E-01 | 9.7329E-02 | 4.8557E-01 | -6.8448E-01 | 5.4015E-01 | -1.7634E-01 | 0 |
| 9 | 0.25026 | -2.9325E-01 | 3.1764E-01 | 8.5644E-03 | -1.1897E-01 | 5.1469E-02 | 1.2937E-02 | 0 |
| 10 | -8.6057 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -14.098 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -2.6292 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.58 | mm | 0.0143 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

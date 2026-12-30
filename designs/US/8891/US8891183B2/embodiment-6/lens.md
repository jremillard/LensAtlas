# Miniature camera lens, 6 elements, 3.52 mm, f/2.25

- lens: US8891183B2/embodiment-6
- source: US8891183B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.52
- f_number: 2.25
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
6 elements and 12 aspheric surfaces. The focal length is 3.52 mm at f/2.25, with a half field of
38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.142 | air | stop |
| 2 | 1.932 | 0.392 | 1.535 / 56.3 | element 1, asphere |
| 3 | 3.191 | 0.073 | air | asphere |
| 4 | 1.514 | 0.24 | 1.535 / 56.3 | element 2, asphere |
| 5 | 1.746 | 0.205 | air | asphere |
| 6 | 9.733 | 0.47 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.637 | 0.236 | air | asphere |
| 8 | -1.016 | 0.305 | 1.65 / 21.4 | element 4, asphere |
| 9 | -2.311 | 0.05 | air | asphere |
| 10 | 1.97 | 0.295 | 1.544 / 55.9 | element 5, asphere |
| 11 | 4.229 | 0.233 | air | asphere |
| 12 | 1.868 | 1.117 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.673 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.413 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.7166 | 8.153E-02 | 1.0565E-01 | -4.5296E-01 | 6.7163E-01 | -4.607E-01 | 0 | 0 |
| 3 | -10 | -3.8605E-01 | 1.1596E+00 | -2.2921E+00 | 2.1674E+00 | -1.0101E+00 | 0 | 0 |
| 4 | -1.257 | -5.9697E-01 | 1.3367E+00 | -2.3606E+00 | 1.9796E+00 | -9.8687E-01 | 0 | 0 |
| 5 | -2.8208 | -2.9181E-01 | 2.8249E-01 | -3.6822E-02 | -8.2935E-01 | 7.7121E-01 | -2.012E-01 | 8.6055E-04 |
| 6 | -10 | -1.6931E-01 | -5.6885E-02 | 1.0048E-01 | -2.9555E-02 | -2.5733E-01 | 2.1533E-01 | 9.7129E-06 |
| 7 | 0.71392 | -1.8959E-01 | -8.6594E-02 | 8.3035E-02 | -4.5434E-02 | 4.3156E-02 | 5.9456E-03 | -1.1161E-05 |
| 8 | -1.2981 | -1.455E-01 | -9.1001E-03 | 4.7752E-01 | -7.6817E-01 | 6.3246E-01 | -1.9163E-01 | 0 |
| 9 | 0.23128 | -3.056E-01 | 3.819E-01 | -2.0567E-01 | 9.9605E-02 | -4.4202E-02 | 1.7793E-02 | 0 |
| 10 | -7.6867 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -10 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -2.1901 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.52 | mm | 0.0141 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

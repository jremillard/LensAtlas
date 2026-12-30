# Miniature camera lens, 6 elements, 4.202 mm, f/2.2

- lens: US9612420B2/embodiment-1
- source: US9612420B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.202
- f_number: 2.2
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.202 mm at f/2.2, with a half field of
34.4 degrees.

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
- Half field: 34.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.307 | air | stop |
| 2 | 1.625 | 0.58 | 1.535 / 55.7 | element 1, asphere |
| 3 | -14.725 | 0.03 | air | asphere |
| 4 | 3.523 | 0.25 | 1.636 / 23.9 | element 2, asphere |
| 5 | 1.561 | 0.352 | air | asphere |
| 6 | -14.348 | 0.379 | 1.535 / 55.7 | element 3, asphere |
| 7 | -2.934 | 0.152 | air | asphere |
| 8 | -3.547 | 0.264 | 1.535 / 55.7 | element 4, asphere |
| 9 | -4.07 | 0.254 | air | asphere |
| 10 | -0.873 | 0.339 | 1.636 / 23.9 | element 5, asphere |
| 11 | -1.148 | 0.03 | air | asphere |
| 12 | 2.377 | 1.114 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.041 | 0.613 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.556 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.00045634 | 6.7167E-03 | 1.8538E-02 | -3.9176E-02 | -1.0811E-02 | 9.5404E-02 | -7.4078E-02 | 0 |
| 3 | 0 | -3.262E-02 | 1.4642E-01 | -1.63E-01 | 2.0028E-02 | 5.2441E-02 | -4.0075E-02 | 0 |
| 4 | -52.632 | -7.4191E-02 | 8.1761E-02 | 4.9488E-02 | -1.6519E-01 | 5.8298E-02 | 2.1197E-02 | 0 |
| 5 | -6.1164 | -1.1837E-02 | 4.7243E-03 | 1.672E-01 | -2.6924E-01 | 1.7021E-01 | -1.9152E-02 | 0 |
| 6 | 0 | -9.8055E-03 | -5.4116E-02 | -6.4053E-03 | 5.7636E-02 | -5.9983E-03 | -8.5519E-03 | 0 |
| 7 | -15.837 | -4.8321E-02 | -6.4782E-02 | 2.0745E-02 | -2.088E-03 | 1.8645E-02 | 2.0068E-04 | 0 |
| 8 | 0 | -1.0989E-01 | -1.0395E-01 | 6.0374E-02 | -4.9845E-02 | 3.0895E-02 | 6.9315E-02 | -4.132E-02 |
| 9 | 2.1865 | -1.0633E-01 | -2.8371E-02 | 2.7606E-02 | 3.4445E-02 | -1.0053E-02 | 6.478E-05 | 9.1006E-04 |
| 10 | -4.3343 | -5.2276E-02 | -2.3355E-03 | 1.0021E-01 | -5.1263E-02 | -1.8825E-03 | 4.9852E-03 | -1.4282E-03 |
| 11 | -0.78791 | 1.3142E-01 | -4.1943E-02 | 2.9576E-02 | 9.6793E-03 | -4.6123E-03 | -3.7577E-03 | 1.2398E-03 |
| 12 | -27.202 | -1.5524E-01 | 9.3582E-02 | -6.5798E-02 | 3.8498E-02 | -1.2233E-02 | 1.9047E-03 | -1.1566E-04 |
| 13 | -9.7729 | -6.6804E-02 | 2.9213E-02 | -1.3656E-02 | 4.4551E-03 | -9.0849E-04 | 1.0171E-04 | -4.6969E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.202 | mm | 0.0168 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

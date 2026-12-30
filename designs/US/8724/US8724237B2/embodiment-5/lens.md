# Miniature camera lens, 6 elements, 4.19 mm, f/2.1

- lens: US8724237B2/embodiment-5
- source: US8724237B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.19
- f_number: 2.1
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.19 mm at f/2.1, with a
half field of 36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.198 | air | stop |
| 2 | 1.975 | 0.514 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.885 | 0.105 | air | asphere |
| 4 | 6.675 | 0.443 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.351 | 0.04 | air | asphere |
| 6 | -96.321 | 0.235 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.828 | 0.283 | air | asphere |
| 8 | 3.594 | 0.358 | 1.607 / 26.6 | element 4, asphere |
| 9 | 4.189 | 0.321 | air | asphere |
| 10 | -3.258 | 0.845 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.908 | 0.035 | air | asphere |
| 12 | 17.644 | 0.662 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.054 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.736 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.68116 | -7.9176E-03 | -1.2698E-02 | 2.1123E-02 | -6.0167E-02 | 3.8868E-02 | -1.3924E-02 | 0 |
| 3 | -29.596 | -6.2401E-02 | -5.4972E-02 | -8.2899E-03 | 7.5451E-02 | -4.1636E-02 | 1.1808E-03 | 0 |
| 4 | -89.131 | -1.0452E-01 | -3.8267E-02 | 9.1065E-02 | 2.8642E-02 | -3.0072E-02 | -7.5516E-04 | 0 |
| 5 | -3.9351 | 8.6084E-03 | -1.7239E-01 | 3.6346E-01 | -3.4443E-01 | 1.7481E-01 | -4.0126E-02 | 0 |
| 6 | 3 | 1.8381E-02 | -1.4464E-01 | 1.4077E-01 | -1.0918E-01 | 4.8993E-02 | -6.1398E-03 | 0 |
| 7 | 0.89683 | -7.0222E-02 | 7.8981E-02 | -1.7718E-01 | 1.8359E-01 | -9.4853E-02 | 1.8228E-02 | 0 |
| 8 | -23.477 | -1.0302E-01 | 2.1443E-02 | -4.125E-03 | -2.9575E-02 | 2.3872E-02 | -1.1166E-02 | 0 |
| 9 | -30 | -7.2677E-02 | -4.3234E-02 | 4.7916E-02 | -3.6734E-02 | 1.3705E-02 | -9.5977E-04 | 6.5294E-05 |
| 10 | -13.051 | -1.0626E-02 | -4.8302E-02 | -1.5008E-02 | 5.1767E-02 | -2.312E-02 | 4.4772E-03 | -6.7817E-04 |
| 11 | -3.8419 | -6.948E-02 | 6.8828E-03 | -2.716E-02 | 4.0938E-02 | -1.7837E-02 | 3.2063E-03 | -2.1906E-04 |
| 12 | -1 | 3.4288E-03 | -1.5139E-01 | 1.4424E-01 | -6.7123E-02 | 1.6361E-02 | -1.9082E-03 | 7.8119E-05 |
| 13 | -6.4072 | -5.9157E-02 | 1.5602E-02 | -2.5967E-03 | 1.166E-04 | 1.9128E-05 | -2.4181E-06 | 8.8414E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.19 | mm | 0.0168 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

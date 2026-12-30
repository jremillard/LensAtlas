# Miniature camera lens, 6 elements, 4.14 mm, f/2

- lens: US8743482B1/embodiment-4
- source: US8743482B1
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.14
- f_number: 2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.14 mm at f/2, with a
half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.338 | air | stop |
| 2 | 1.652 | 0.582 | 1.544 / 55.9 | element 1, asphere |
| 3 | 9.473 | 0.134 | air | asphere |
| 4 | -4.595 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | -100 | 0.283 | air | asphere |
| 6 | 3.274 | 0.365 | 1.535 / 55.7 | element 3, asphere |
| 7 | 3.967 | 0.311 | air | asphere |
| 8 | -15.837 | 0.775 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.495 | 0.1 | air | asphere |
| 10 | -0.919 | 0.31 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.099 | 0.348 | air | asphere |
| 12 | -81.037 | 0.864 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.636 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.281 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.15309 | -4.2775E-03 | 1.8209E-02 | -3.2768E-02 | -3.3257E-03 | 4.1431E-02 | -3.4201E-02 | 0 |
| 3 | -1 | -2.6696E-02 | -1.6805E-03 | 2.3401E-03 | -2.2775E-02 | -3.8259E-03 | 5.5021E-03 | 0 |
| 4 | -7.3151 | 1.4295E-02 | 7.9031E-02 | -5.6588E-02 | 1.8676E-03 | 1.1313E-02 | 6.2382E-03 | 0 |
| 5 | 3 | 1.8706E-02 | 1.1065E-01 | -1.5591E-02 | -7.6547E-02 | 9.271E-02 | -1.7416E-02 | 0 |
| 6 | -20 | -9.5698E-02 | 5.1539E-03 | -4.7372E-02 | 2.9776E-02 | -2.309E-02 | 5.2965E-03 | 0 |
| 7 | 0.85448 | -1.125E-01 | 2.5204E-04 | -2.3921E-02 | 2.1476E-03 | -1.1293E-03 | 5.397E-04 | 0 |
| 8 | -1 | -4.5807E-02 | -4.4139E-02 | 3.0636E-02 | -2.0473E-02 | -2.9306E-02 | 3.1706E-02 | -7.5426E-03 |
| 9 | -5.3384 | -1.1181E-01 | 1.806E-02 | 4.1047E-03 | -9.4463E-04 | -3.2449E-03 | 7.9321E-04 | 2.0537E-04 |
| 10 | -1.8788 | 1.6537E-01 | -1.6568E-01 | 9.9757E-02 | -2.242E-02 | -3.3583E-03 | 1.9039E-03 | -2.2274E-04 |
| 11 | -1.9818 | 1.1489E-01 | -6.2692E-02 | 8.6971E-03 | 5.9068E-03 | -5.7602E-04 | -9.217E-04 | 1.9183E-04 |
| 12 | -20 | -1.2342E-01 | 4.7176E-02 | -2.6687E-02 | 1.1912E-02 | -2.8452E-03 | 3.6197E-04 | -1.9971E-05 |
| 13 | -7.7416 | -4.634E-02 | 1.8239E-02 | -6.1796E-03 | 1.3706E-03 | -1.8769E-04 | 1.3837E-05 | -4.0281E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.14 | mm | 0.0166 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A12 of surface 9 is -3.2449E-03, the patent text has -3.2449E-04. As printed
  the light spot grows to 0.3 mm at half the field, with the corrected number it stays near 0.01 mm.
  The sister examples have about -4E-03 there.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints A12 of surface 9 as -3.2449E-04. With -0.0032449 the image of a point is 0.3 um
  wide per mm of focal length in place of 80, so the printed number is a misprint. The table has the
  corrected number.

# Miniature camera lens, 6 elements, 3.39 mm, f/2.2

- lens: US8687292B2/embodiment-8
- source: US8687292B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.39
- f_number: 2.2
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image system lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.39 mm at f/2.2, with a half field
of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.166 | 0.153 | 1.64 / 23.3 | element 1, asphere |
| 2 | 1.575 | 0.045 | air | asphere |
| 3 | 1.473 | 0.538 | 1.544 / 55.9 | element 2, asphere |
| 4 | -100 | -0.001 | air | asphere |
| 5 | infinity | 0.416 | air | stop |
| 6 | -6.478 | 0.4 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.922 | 0.275 | air | asphere |
| 8 | -1.007 | 0.25 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.775 | 0.03 | air | asphere |
| 10 | 1.814 | 0.507 | 1.544 / 55.9 | element 5, asphere |
| 11 | 12.906 | 0.316 | air | asphere |
| 12 | 2.617 | 0.793 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.341 | 0.45 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.282 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.044038 | -1.2905E-01 | 2.9857E-01 | -5.1595E-01 | 3.5499E-01 | -1.0179E-01 | 0 | 0 |
| 2 | -7.8141 | -1.1984E-01 | 9.0811E-01 | -1.8798E+00 | 1.7643E+00 | -6.6164E-01 | 0 | 0 |
| 3 | -3.3795 | -1.5587E-01 | 8.4778E-01 | -1.5275E+00 | 1.3745E+00 | -4.0218E-01 | 0 | 0 |
| 4 | -1 | -6.9591E-02 | -5.8127E-02 | 1.0845E-01 | 1.8344E-01 | -5.1178E-01 | 4.7318E-01 | 0 |
| 6 | -1 | -2.2264E-01 | -2.684E-02 | -1.4853E-01 | 1.2817E-01 | 1.6134E-01 | -1.1844E-01 | 0 |
| 7 | -7.6897 | -2.9389E-01 | -2.9731E-02 | -8.0225E-02 | 2.1444E-01 | -9.6216E-02 | 1.347E-02 | 0 |
| 8 | -3.4056 | -3.5926E-01 | 9.8381E-02 | 4.8811E-01 | -7.0095E-01 | 5.1312E-01 | -1.4732E-01 | 0 |
| 9 | 0.018392 | -2.6585E-01 | 3.0181E-01 | -3.1396E-03 | -1.1924E-01 | 5.3016E-02 | 6.863E-03 | 0 |
| 10 | -15.1 | 7.6862E-02 | -1.5997E-01 | 9.0526E-02 | -3.2593E-02 | -9.975E-04 | 2.4837E-03 | -9.6081E-05 |
| 11 | 2.1574 | 2.2322E-01 | -3.6728E-01 | 3.0769E-01 | -1.7255E-01 | 6.0487E-02 | -1.1517E-02 | 8.7603E-04 |
| 12 | -11.532 | -1.8406E-01 | 3.3614E-02 | 1.8599E-02 | -1.0054E-02 | 2.2845E-03 | -2.3372E-04 | -9.4301E-06 |
| 13 | -3.294 | -1.6246E-01 | 9.2535E-02 | -4.2289E-02 | 1.2991E-02 | -2.4528E-03 | 2.5544E-04 | -1.1294E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.39 | mm | 0.0136 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A10 of surface 10 is -3.2593E-02, the patent text has -2.2593E-02. As printed
  the light spot grows to 0.6 mm at the edge of the field. The sister examples have -3.0E-02 to
  -3.2E-02 there.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

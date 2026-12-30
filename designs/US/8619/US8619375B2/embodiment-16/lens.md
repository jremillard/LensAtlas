# Miniature camera lens, 4 elements, 2.823 mm, f/2.4

- lens: US8619375B2/embodiment-16
- source: US8619375B2
- example: Embodiment 16, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.823
- f_number: 2.4
- half_field_deg: 38.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Japan R D Center from the patent "Image pickup lens". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.823 mm at f/2.4, with a half field of
38.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.02 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.569 | 0.574 | 1.544 / 56.1 | element 1, asphere |
| 2 | -6.639 | 0.038 | air | asphere |
| 3 | 32.148 | 0.3 | 1.6142 / 25.6 | element 2, asphere |
| 4 | 2.446 | 0.467 | air | asphere |
| 5 | -3.267 | 0.61 | 1.544 / 56.1 | element 3, asphere |
| 6 | -0.853 | 0.154 | air | asphere |
| 7 | 6.879 | 0.445 | 1.544 / 56.1 | element 4, asphere |
| 8 | 0.969 | 0.5 | air | asphere |
| 9 | infinity | 0.145 | 1.517 / 64.17 |  |
| 10 | infinity | 0.447 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.8184E+00 | 1.1146E-02 | 1.5533E-01 | -7.9384E-01 | 4.5016E-01 | 8.4317E-01 | 8.5320E-01 | -3.1326E+00 |
| 2 | -1.0378E+01 | -8.8632E-02 | -3.0322E-01 | 3.1697E-01 | -1.4871E-01 | -3.4681E-01 | -3.6506E-01 | 9.7190E-01 |
| 3 | 7.4774E+02 | -7.2129E-02 | -1.6932E-01 | 2.3313E-02 | 5.6897E-01 | -6.4350E-01 | -2.4060E-01 | 6.2937E-01 |
| 4 | 4.6432E+00 | 4.2166E-02 | -1.6127E-01 | 1.0253E-01 | 7.1736E-02 | -4.2920E-02 | 5.1079E-02 | -1.4106E-01 |
| 5 | -8.8339E+00 | 4.0968E-02 | -5.4706E-02 | 3.5823E-02 | -6.6339E-02 | 2.1539E-02 | 5.7504E-02 | -5.5710E-02 |
| 6 | -3.7012E+00 | -1.1957E-01 | 1.0153E-01 | -6.4485E-03 | -3.0621E-03 | 2.8512E-03 | 6.5568E-04 | -7.5603E-04 |
| 7 | 1.2903E+01 | -1.6412E-01 | 5.8105E-02 | 6.7739E-03 | -7.6926E-03 | 1.3565E-03 | -3.1187E-05 | -1.2656E-05 |
| 8 | -5.8420E+00 | -1.2132E-01 | 5.4020E-02 | -1.8315E-02 | 3.9258E-03 | -3.7036E-04 | -1.1882E-05 | 2.6099E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.823 | mm | 0.0113 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 8, A14 is used with a minus sign, which the text does not show. With a plus sign the light
  spot is 5 times larger.

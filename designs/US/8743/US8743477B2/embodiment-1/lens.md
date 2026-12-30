# Miniature camera lens, 6 elements, 2.83 mm, f/2.45

- lens: US8743477B2/embodiment-1
- source: US8743477B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 2.45
- half_field_deg: 44.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 2.83 mm at f/2.45, with a
half field of 44.4 degrees.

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
- Half field: 44.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.035 | air | stop |
| 2 | 2.786 | 0.298 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.367 | 0.056 | air | asphere |
| 4 | 1.356 | 0.313 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.868 | 0.138 | air | asphere |
| 6 | 2.811 | 0.566 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.141 | 0.224 | air | asphere |
| 8 | -0.722 | 0.279 | 1.634 / 23.8 | element 4, asphere |
| 9 | -1.574 | 0.04 | air | asphere |
| 10 | 3.521 | 0.681 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.017 | 0.035 | air | asphere |
| 12 | 2.093 | 0.453 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.697 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.351 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.6027 | -2.7278E-02 | 1.4119E-01 | -3.3789E-01 | -2.0299E+00 | 8.399E+00 | -1.0058E+01 |
| 3 | 0 | -5.4362E-01 | 8.8317E-01 | -1.7012E+00 | 1.4407E-01 | 6.6949E-01 | -3.4243E-01 |
| 4 | -7.2286 | -2.5632E-01 | 6.5866E-01 | -1.8268E+00 | -5.2917E-01 | 5.8302E+00 | -7.9848E+00 |
| 5 | -4.3823 | -1.5591E-01 | 2.5435E-01 | -6.5986E-01 | 4.5416E-01 | -2.6226E-01 | 4.8091E-03 |
| 6 | -2.1551 | -1.5091E-01 | -1.7033E-02 | -1.1738E-02 | -1.0724E-01 | 1.6542E-01 | -3.3066E-02 |
| 7 | 2.1714 | -8.8559E-03 | -1.7726E-01 | 7.525E-03 | -1.1816E-02 | 7.6299E-02 | -1.7865E-02 |
| 8 | -1.6969 | 4.6932E-01 | -8.0602E-01 | 1.0985E+00 | -9.9476E-01 | 5.7139E-01 | -1.71E-01 |
| 9 | -2.1549 | 1.8534E-01 | -2.1652E-01 | 3.3559E-01 | -2.6455E-01 | 9.9179E-02 | -1.458E-02 |
| 10 | -13.94 | -1.5745E-01 | 1.9911E-01 | -1.0662E-01 | 1.4964E-02 | 6.2629E-03 | -2.3608E-03 |
| 11 | -5.5587 | -3.4212E-02 | 1.9661E-03 | 1.0841E-01 | -8.6165E-02 | 2.5445E-02 | -2.6921E-03 |
| 12 | -15.497 | -1.2472E-01 | 3.7232E-02 | -6.3759E-03 | 5.673E-04 | 1.6531E-04 | -3.5621E-05 |
| 13 | -4.3247 | -8.6055E-02 | 2.8202E-02 | -7.1746E-03 | 1.1297E-03 | -1.1439E-04 | 5.5953E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0113 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

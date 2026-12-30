# Camera lens, 10 elements, f/3

- lens: US11054615B2/embodiment-6
- source: US11054615B2
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 10
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22
- f_number: 3
- half_field_deg: 7.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
device comprising same". It has 10 elements and 20 aspheric surfaces. The patent prints no focal
length; the table gives 22 mm at f/3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 7.333.
- Half field: 7.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.49851 | 1.483 | 1.5348 / 55.7 | element 1, asphere |
| 2 | 25.85103 | 0.2 | air | asphere |
| 3 | 9.9135 | 1.022 | 1.5348 / 55.7 | element 2, asphere |
| 4 | -43.02622 | 0.252 | air | asphere |
| 5 | -65.51767 | 0.4 | 1.604126 / 28 | element 3, asphere |
| 6 | 10.21247 | 0.364 | air | asphere |
| 7 | 12.72517 | 0.689 | 1.65038 / 22 | element 4, asphere |
| 8 | 30.03614 | 0.283 | air | asphere |
| 9 | 205.53638 | 0.405 | 1.5974 / 30 | element 5, asphere |
| 10 | 12.33428 | 0.288 | air | asphere |
| 11 | 17.01529 | 0.4 | 1.595511 / 30 | element 6, asphere |
| 12 | 4.34078 | 0.4 | air | asphere |
| 13 | 3.65713 | 1.025 | 1.5348 / 55.7 | element 7, asphere |
| 14 | 14.7872 | 0.402 | air | asphere |
| 15 | 59.48557 | 0.4 | 1.589673 / 32 | element 8, asphere |
| 16 | 7.74161 | 3.7 | air | asphere |
| 17 | -4.22852 | 0.4 | 1.5441 / 56.1 | element 9, asphere |
| 18 | 80.77905 | 1.772 | air | asphere |
| 19 | 9.93795 | 1.401 | 1.65038 / 22 | element 10, asphere |
| 20 | -16.63131 | 1.4 | air | asphere |
| 21 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.144345 | -5.7367E-05 | -3.012E-06 | 3.5851E-08 | -4.3236E-09 |
| 2 | 1 | 5.0569E-05 | 2.2151E-06 | 2.7148E-08 | 1.1914E-08 |
| 3 | -0.429519 | -7.1341E-05 | -3.2949E-06 | 6.2075E-08 | 6.857E-09 |
| 4 | -1.372837 | 1.276E-05 | -8.8729E-07 | -1.6016E-07 | -8.0876E-09 |
| 5 | 1.878695 | 2.5966E-05 | 8.3768E-07 | -6.0648E-08 | -1.7604E-08 |
| 6 | -0.962142 | -8.4395E-05 | -5.1579E-06 | -1.9737E-07 | 2.4475E-08 |
| 7 | 0.993781 | 1.944E-04 | 1.317E-05 | 3.8848E-07 | -1.8762E-08 |
| 8 | -0.927218 | -1.1313E-04 | -1.4988E-05 | -6.7674E-07 | 3.4681E-08 |
| 9 | 1.84179 | -1.6171E-04 | -8.9479E-06 | 2.5891E-08 | 2.2104E-07 |
| 10 | 1 | 2.5366E-04 | 7.6392E-06 | -9.6552E-07 | -8.0659E-07 |
| 11 | -1 | -5.0139E-04 | -4.8024E-05 | -5.9957E-06 | -4.5267E-07 |
| 12 | 0.139846 | 1.729E-04 | -2.9764E-05 | 5.8472E-06 | 1.1252E-06 |
| 13 | 0.3852 | 1.1505E-03 | 2.1358E-04 | 1.0196E-05 | 4.1219E-06 |
| 14 | 0.706629 | 2.0068E-05 | -3.7812E-05 | -2.4639E-05 | -1.6111E-05 |
| 15 | -10 | -1.6008E-03 | -3.5388E-04 | -6.8098E-05 | -1.2231E-05 |
| 16 | 1 | 3.7834E-03 | 4.1548E-04 | -3.4326E-05 | 2.6467E-05 |
| 17 | -0.574096 | 2.6144E-03 | -1.4916E-04 | 5.6093E-05 | -2.4597E-05 |
| 18 | -10 | 1.8359E-03 | 3.0244E-04 | -8.3205E-06 | -1.1236E-05 |
| 19 | 1.787999 | -5.1498E-03 | 5.9412E-06 | 3.8163E-05 | -1.576E-06 |
| 20 | 0.034682 | -8.1777E-03 | 3.174E-04 | 5.2091E-06 | 2.3642E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.4 | mm | 0.44 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 22 | mm | 0.088 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 22 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 3.

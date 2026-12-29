# Telephoto lens, 12 elements, 295.3 mm, f/2.88

- lens: US5973836A/embodiment-3
- source: US5973836A
- example: Embodiment 3, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 295.3
- f_number: 2.88
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Minolta Co., Ltd. from the patent "Optical system having an optical system shake
compensating function". It has 12 elements and 2 aspheric surfaces. The focal length is 295.3 mm at
f/2.88, with a half field of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 19 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.791 | 16 | 1.4952 / 79.74 | element 1 |
| 2 | -627.872 | 0.4 | air |  |
| 3 | 131.088 | 14 | 1.4952 / 79.74 | element 2 |
| 4 | -624.766 | 2 | air |  |
| 5 | -557.094 | 3.5 | 1.74 / 31.72 | element 3 |
| 6 | 308.127 | 78 | air |  |
| 7 | -89.99 | 1.7 | 1.66608 / 47.95 | element 4 |
| 8 | -245.002 | 3.365 | air |  |
| 9 | 625.958 | 5.5 | 1.5168 / 64.2 | element 5 |
| 10 | -117.962 | 6 | air |  |
| 11 | -2511.111 | 5.5 | 1.70055 / 30.11 | element 6 |
| 12 | -69.899 | 1.5 | 1.58913 / 61.11 | element 7 |
| 13 | 377.175 | 3 | air |  |
| 14 | -264.704 | 3.34 | 1.66998 / 39.23 | element 8 |
| 15 | -100 | 1.894 | 1.6779 / 55.38 | element 9 |
| 16 | 65.865 | 3 | air | asphere |
| 17 | 100.769 | 1.5 | 1.4914 / 57.82 | element 10, asphere |
| 18 | 99.255 | 10.252 | air |  |
| 19 | infinity | 1.6 | air | stop |
| 20 | 370.033 | 1.6 | 1.64769 / 33.88 | element 11 |
| 21 | 78.943 | 6 | 1.60311 / 60.74 | element 12 |
| 22 | -89.239 | 93.64672 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 16 | 0 | -5.5841E-07 | -1.9718E-10 |
| 17 | 0 | -7.0834E-07 | -1.1493E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 295.3 | mm | 1.18 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.

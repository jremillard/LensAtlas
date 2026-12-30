# Zoom lens, 12 elements, 6.541 to 26.165 mm, f/3.81 to 5.26

- lens: US8896942B2/embodiment-1
- source: US8896942B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.541 to 26.165
- f_number: 3.81 to 5.26
- half_field_deg: 31.45 to 8.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens system and image pickup
apparatus". It has 12 elements and 7 aspheric surfaces. The focal length is 6.541 to 26.165 mm at
f/3.81 to 5.26, with a half field of 31.45 to 8.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.541 | 3.81 | 31.446 | 0.9 | 8.355 | 9.044 | 2.682 | 0.613725 |
| 2 | 15.364 | 4.966 | 14.593 | 5.083 | 4.172 | 4.662 | 7.064 | 0.531883 |
| 3 | 26.165 | 5.265 | 8.692 | 7.755 | 1.5 | 3.755 | 7.971 | 0.562277 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.968 | 0.6 | 1.944509 / 18.244 | element 1 |
| 2 | 16.727 | 1.09 | air |  |
| 3 | infinity | 7.6 | 1.834001 / 37.3451 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 10.794 | 2.02 | 1.715376 / 53.6409 | element 2, asphere |
| 6 | -27.343 | d6 | air | asphere |
| 7 | -9.003 | 0.6 | 1.851348 / 40.1045 | element 3, asphere |
| 8 | 5.411 | 0.41 | air | asphere |
| 9 | 9.614 | 0.45 | 1.502411 / 68.8115 | element 4 |
| 10 | 5.547 | 1.21 | 1.945945 / 17.9843 | element 5 |
| 11 | 14.418 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 8.085 | 1.41 | 1.843155 / 40.2115 | element 6, asphere |
| 14 | -29.789 | 0.1 | air | asphere |
| 15 | 5.233 | 1.17 | 1.545552 / 63.9776 | element 7 |
| 16 | -32.993 | 0.4 | 1.909583 / 30.8317 | element 8 |
| 17 | 4.806 | d17 | air |  |
| 18 | 6.647 | 2.14 | 1.611207 / 60.8045 | element 9, asphere |
| 19 | -18.265 | 0.12 | air |  |
| 20 | 8.943 | 2.23 | 1.495721 / 69.5055 | element 10 |
| 21 | -6.143 | 0.58 | 1.891174 / 35.9773 | element 11 |
| 22 | 6.041 | d22 | air |  |
| 23 | -29.015 | 1.75 | 1.538944 / 46.0098 | element 12 |
| 24 | -7.563 | 0.21 | air |  |
| 25 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 26 | infinity | 0.3 | air |  |
| 27 | infinity | 0.5 | 1.516798 / 64.1983 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 8.576077E-06 | 9.786148E-07 | 1.66835E-08 | 0 |
| 6 | -1 | 3.972342E-05 | 1.767054E-06 | -1.218841E-08 | 0 |
| 7 | -0.59723 | 1.372863E-03 | -1.340997E-04 | 1.590211E-05 | -6.648233E-07 |
| 8 | -0.23739 | 6.830944E-04 | -2.036574E-04 | 3.301372E-05 | -1.631E-06 |
| 13 | -0.05733 | -2.379939E-04 | 0 | 0 | 0 |
| 14 | -1 | -8.239195E-05 | 0 | 0 | 0 |
| 18 | 0.85024 | -6.550695E-04 | -1.215594E-06 | -1.02026E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.541 | mm | 0.0262 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 15.364 | mm | 0.0615 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 26.165 | mm | 0.105 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

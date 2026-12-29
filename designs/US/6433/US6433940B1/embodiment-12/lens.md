# Zoom lens, 10 elements, 39.341 to 154.516 mm, f/4.84 to 12.61

- lens: US6433940B1/embodiment-12
- source: US6433940B1
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.341 to 154.516
- f_number: 4.84 to 12.61
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 10 elements
and 2 aspheric surfaces. The focal length is 39.341 to 154.516 mm at f/4.84 to 12.61. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 39.34121 | 4.84 | not given | 2.5 | 13.65201 | 6.77765 |
| 2 | 77.94504 | 7.51 | not given | 12.16724 | 6.85601 | 27.02242 |
| 3 | 154.51615 | 12.61 | not given | 17.11258 | 2.68979 | 67.0983 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.4108 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | -56.5926 | 0.15 | air |  |
| 3 | 29.0859 | 3.8 | 1.48749 / 70.23 | element 2 |
| 4 | -77.9135 | d4 | air |  |
| 5 | -20.0548 | 1.5 | 1.834 / 37.16 | element 3 |
| 6 | 14.2756 | 2.85 | 1.72825 / 28.46 | element 4 |
| 7 | -158.9545 | 0.15 | air |  |
| 8 | 22.6216 | 5.6315 | 1.80809 / 22.76 | element 5 |
| 9 | 15.9458 | 2.9 | 1.51742 / 52.43 | element 6 |
| 10 | -29.4439 | 0.15 | air |  |
| 11 | 55.4112 | 2.2 | 1.51633 / 64.14 | element 7 |
| 12 | -26.3943 | 0.5 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | -47.0444 | 1.6 | 1.801 / 34.97 | element 8, asphere |
| 15 | 63.254 | 0.29 | air |  |
| 16 | 46.521 | 2.8 | 1.80809 / 22.76 | element 9 |
| 17 | -103.21 | 4.7038 | air |  |
| 18 | -11.1087 | 1.68 | 1.6968 / 55.53 | element 10 |
| 19 | -55.0157 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.793 | 2.2146E-05 | 1.7367E-07 | -3.1388E-09 | -4.0872E-11 |
| 14 | -18.4524 | 2.4464E-05 | 1.3026E-07 | 4.48E-09 | -2.6832E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.34121 | mm | 0.157 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 77.94504 | mm | 0.312 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 154.51615 | mm | 0.618 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

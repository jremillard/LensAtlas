# Zoom lens, 11 elements, 29.019 to 86.513 mm, f/3.7 to 10.26

- lens: US5724192A/embodiment-2
- source: US5724192A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.019 to 86.513
- f_number: 3.7 to 10.26
- half_field_deg: 37.08 to 13.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Wide-angle zoom lens". It has 11
elements with spherical surfaces only. The focal length is 29.019 to 86.513 mm at f/3.7 to 10.26, with a half field of 37.08 to 13.91
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 29.019 | 3.7 | 37.08 | 2.89 | 9.07 | 8.48279 |
| 2 | 86.513 | 10.26 | 13.91 | 8.63 | 1.57 | 56.380263 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.22 | 1.15 | 1.84666 / 23.78 | element 1 |
| 2 | -63.28 | 0.1 | air |  |
| 3 | 173.961 | 3.4 | 1.58913 / 61.25 | element 2 |
| 4 | -26.734 | d4 | air |  |
| 5 | -15.939 | 0.85 | 1.8042 / 46.5 | element 3 |
| 6 | 9.301 | 3.08 | 1.72825 / 28.32 | element 4 |
| 7 | -56.868 | 0.37 | air |  |
| 8 | 21.385 | 3.86 | 1.51823 / 58.96 | element 5 |
| 9 | -7.731 | 6.1 | 1.7859 / 43.93 | element 6 |
| 10 | -12.206 | 0.1 | air |  |
| 11 | 32.85 | 2.8 | 1.5168 / 64.2 | element 7 |
| 12 | -11.482 | 0.8 | 1.84666 / 23.78 | element 8 |
| 13 | -34.5 | 1.2 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -82.495 | 2.9 | 1.80518 / 25.46 | element 9 |
| 16 | -16.65 | 0.1 | air |  |
| 17 | -22.913 | 1 | 1.62299 / 58.12 | element 10 |
| 18 | 62.21 | 3.89 | air |  |
| 19 | -10.996 | 1.2 | 1.757 / 47.71 | element 11 |
| 20 | -89.15 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.019 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 86.513 | mm | 0.346 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.483 | mm | 0.0509 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.38 | mm | 0.226 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 1 is printed as -26.220 and taken as -29.220. The
  printed value of condition 4, -2.716, follows only from this radius. The focal lengths and the
  back focus (8.483 and 56.38) then agree with the print to 0.01 %.

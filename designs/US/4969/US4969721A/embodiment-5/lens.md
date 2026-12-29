# Zoom lens, 9 elements, 9.27 to 26.19 mm, f/2.8

- lens: US4969721A/embodiment-5
- source: US4969721A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 26.19
- f_number: 2.8
- half_field_deg: 24.35 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and
one aspheric surface. The focal length is 9.27 to 26.19 mm at f/2.8, with a half field of 24.35 to
9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 2.8 | 24.35 | 0.6 | 0.8 | 13.816 | 0.237511 |
| 2 | 15.58 | 2.8 | not given | 7.63 | 1.582 | 6.004 | 0.237576 |
| 3 | 26.19 | 2.8 | 9.1 | 13.116 | 0.8 | 1.3 | 0.23757 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.3585 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 15.4113 | 0.32 | air |  |
| 3 | 16.3678 | 5.2 | 1.6968 / 55.52 | element 2 |
| 4 | 289.7401 | d4 | air |  |
| 5 | 53.8105 | 0.9 | 1.834 / 37.16 | element 3 |
| 6 | 8.8546 | 2.3 | air |  |
| 7 | -18.1138 | 0.9 | 1.6968 / 55.52 | element 4 |
| 8 | 36.9531 | d8 | air |  |
| 9 | 22.7181 | 2.2 | 1.84666 / 23.78 | element 5 |
| 10 | -24 | 1 | 1.6968 / 55.52 | element 6 |
| 11 | 44346.888 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 10.7102 | 6.2055 | 1.70154 / 41.21 | element 7 |
| 14 | -23.6782 | 0.2 | air |  |
| 15 | -14.1954 | 1 | 1.84666 / 23.78 | element 8 |
| 16 | 13.929 | 2.8026 | air |  |
| 17 | 17.408 | 5 | 1.6968 / 55.52 | element 9, asphere |
| 18 | -11.4365 | 4 | air |  |
| 19 | infinity | 10.1 | 1.51633 / 64.15 |  |
| 20 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 21 | infinity | 1.21 | air |  |
| 22 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | -2.6854E-04 | 1.3179E-06 | -2.8548E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 15.58 | mm | 0.0623 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 26.19 | mm | 0.105 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 15.6909). The
  printed middle focal length is the geometric mean of the two others, not that of the printed
  spaces.

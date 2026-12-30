# Zoom lens, 15 elements, 24.7 to 82.5 mm, f/3.6 to 4.6

- lens: US5528423A/embodiment-1
- source: US5528423A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 82.5
- f_number: 3.6 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Inner focusing zoom lens system". It has 15
elements and one aspheric surface. The focal length is 24.7 to 82.5 mm at f/3.6 to 4.6. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 3.6 | not given | 1.7 | 12.153 | 5.5 | 36.98455 |
| 2 | 50 | 4.3 | not given | 18.237 | 4.736 | 1.9 | 52.497964 |
| 3 | 82.5 | 4.6 | not given | 28.537 | 0.8 | 0.9 | 64.929593 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200.331 | 2 | 1.8335 / 21 | element 1 |
| 2 | 87 | 5.8 | 1.618 / 63.39 | element 2 |
| 3 | -881.632 | 0.1 | air |  |
| 4 | 41.342 | 5.3 | 1.6968 / 56.47 | element 3 |
| 5 | 89.225 | d5 | air |  |
| 6 | 89.225 | 1.2 | 1.85 / 40.04 | element 4, asphere |
| 7 | 14.021 | 5.529 | air |  |
| 8 | -45.837 | 2.5 | 1.67339 / 29.25 | element 5 |
| 9 | -20 | 1.047 | 1.7725 / 49.77 | element 6 |
| 10 | 32.707 | 0.291 | air |  |
| 11 | 27.191 | 3.829 | 1.75 / 25.14 | element 7 |
| 12 | -45.555 | 1.77 | air |  |
| 13 | -17.951 | 1.067 | 1.7545 / 51.57 | element 8 |
| 14 | -32.035 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 39.112 | 2.5 | 1.51728 / 69.68 | element 9 |
| 17 | 809.822 | 0.12 | air |  |
| 18 | 32.542 | 4.5 | 1.51728 / 69.68 | element 10 |
| 19 | -32 | 1.2 | 1.75 / 25.14 | element 11 |
| 20 | -49.976 | 2.4 | air |  |
| 21 | -20.751 | 1.3 | 1.84666 / 23.82 | element 12 |
| 22 | -27.418 | d22 | air |  |
| 23 | 29.615 | 5 | 1.5168 / 64.2 | element 13 |
| 24 | -35.009 | 4 | air |  |
| 25 | 983.574 | 1.2 | 1.80741 / 31.59 | element 14, asphere |
| 26 | 34.487 | 2.5 | air |  |
| 27 | -85.278 | 2.5 | 1.618 / 63.39 | element 15 |
| 28 | -54.099 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.286281E-05 | -3.790939E-08 | 4.108901E-10 | -2.502997E-12 | 6.666279E-15 |
| 25 | 0 | -3.808081E-05 | -3.036633E-08 | -4.328021E-10 | 2.723891E-13 | 1.121666E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

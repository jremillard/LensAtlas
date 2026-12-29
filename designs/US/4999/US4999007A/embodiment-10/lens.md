# Zoom lens, 5 elements, 5.5 to 11 mm, f/2.8 to 2.94

- lens: US4999007A/embodiment-10
- source: US4999007A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 11
- f_number: 2.8 to 2.94
- half_field_deg: 36.05 to 20
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 5 elements
and 2 aspheric surfaces. The focal length is 5.5 to 11 mm at f/2.8 to 2.94, with a half field of
36.05 to 20 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d5 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 5.5 | 2.8 | 36.05 | 37.671 | 3.164 | 4.457 | 12.684413 |
| 2 | 7.8 | not given | not given | 19.149 | 2.633 | 3.179 | 13.962625 |
| 3 | 11 | 2.94 | 20 | 4.634 | 1.319 | 1.332 | 15.810379 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.441 | 1 | 1.6968 / 56.49 | element 1, asphere |
| 2 | 13.2267 | d2 | air |  |
| 3 | 12.9067 | 1.7672 | 1.74077 / 27.79 | element 2 |
| 4 | 43.5215 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -4.6067 | 0.6133 | 1.7847 / 26.22 | element 3 |
| 7 | 29.0953 | 0.3 | air |  |
| 8 | 85.3979 | 1.2814 | 1.7865 / 50 | element 4 |
| 9 | -8.4203 | 0.0007 | air |  |
| 10 | 115.2802 | 1.4593 | 1.7865 / 50 | element 5 |
| 11 | -7.3823 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.7239E-05 | -2.4124E-08 | 7.1417E-11 |
| 11 | 0 | 2.3588E-04 | 5.2892E-06 | -2.7177E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.05 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 7.8 | mm | 0.05 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 11 | mm | 0.5 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 7.49995). The
  printed middle focal length is the geometric mean of the two others, not that of the printed
  spaces.

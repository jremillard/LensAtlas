# Zoom lens, 7 elements, 10 to 20 mm, f/2.7

- lens: US4911540A/embodiment-5
- source: US4911540A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 20
- f_number: 2.7
- half_field_deg: 22.9 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements and
one aspheric surface. The focal length is 10 to 20 mm at f/2.7, with a half field of 22.9 to 11.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.7 | 22.9 | 0.6 | 0.8 | 10.053 | 0.226663 |
| 2 | 14 | 2.7 | not given | 5.291 | 1.121 | 5.042 | 0.226364 |
| 3 | 20 | 2.7 | 11.9 | 9.353 | 0.8 | 1.3 | 0.226748 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.8561 | 5 | 1.49216 / 57.5 | element 1, asphere |
| 2 | -141.5073 | d2 | air |  |
| 3 | 74.6283 | 0.9 | 1.49216 / 57.5 | element 2 |
| 4 | 6.8432 | 3 | air |  |
| 5 | -16.6636 | 0.9 | 1.49216 / 57.5 | element 3 |
| 6 | 14.1215 | d6 | air |  |
| 7 | 12.6485 | 2.2 | 1.58362 / 30.37 | element 4 |
| 8 | infinity | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 10.5399 | 2.4 | 1.7725 / 49.66 | element 5 |
| 11 | -17.4206 | 0.25 | air |  |
| 12 | -9.9274 | 1.6767 | 1.84666 / 23.78 | element 6 |
| 13 | 9.9274 | 0.7778 | air |  |
| 14 | 19.501 | 2.5 | 1.85026 / 32.28 | element 7 |
| 15 | -9.6564 | 4 | air |  |
| 16 | infinity | 9.4 | 1.51633 / 64.15 |  |
| 17 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 18 | infinity | 0.9 | air |  |
| 19 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 20 | infinity | 0.31 | air |  |
| 21 | infinity | 0.6 | 1.4879 / 70.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -3.2875E-06 | 8.6221E-08 | -7.6538E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 14.1483). The
  patent means something else, or the number was misread.

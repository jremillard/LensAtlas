# Zoom lens, 10 elements, 6.179 to 59.832 mm, f/1.58

- lens: US5235466A/embodiment-1-lens-table-503
- source: US5235466A
- example: Embodiment 1 lens table 503, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.179 to 59.832
- f_number: 1.58
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens". It has 10
elements and 3 aspheric surfaces. The focal length is 6.179 to 59.832 mm at f/1.58. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.179 | 1.57683 | not given | 1 | 20.353 | 8.197 | 2.019 | 0.777646 |
| 2 | 31.422 | 1.57683 | not given | 14.96 | 6.393 | 3.166 | 7.05 | 0.258405 |
| 3 | 59.832 | 1.57683 | not given | 18.678 | 2.675 | 6.461 | 3.756 | -1.127343 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.229 | 1 | 1.80518 / 25.4 | element 1 |
| 2 | 20.006 | 6.8 | 1.58913 / 61.2 | element 2 |
| 3 | -82.73 | 0.15 | air |  |
| 4 | 18.494 | 2.2 | 1.6779 / 55.5 | element 3 |
| 5 | 26.387 | d5 | air |  |
| 6 | 26.387 | 0.7 | 1.7725 / 49.6 | element 4 |
| 7 | 7.456 | 2.9 | air |  |
| 8 | -9.196 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 7.454 | 2.9 | 1.84666 / 23.9 | element 6 |
| 10 | -719.037 | d10 | air |  |
| 11 | 15.988 | 3 | 1.51565 / 63.9 | element 7, asphere |
| 12 | -52.336 | d12 | air | asphere |
| 13 | -12.188 | 0.7 | 1.84666 / 23.9 | element 8 |
| 14 | -52.923 | 0.15 | air |  |
| 15 | 54.8 | 3 | 1.51633 / 64.1 | element 9 |
| 16 | -14.606 | 0.15 | air |  |
| 17 | 29.447 | 3.1 | 1.51565 / 63.9 | element 10 |
| 18 | -16.291 | d18 | air | asphere |
| 19 | infinity | 20 | 1.58913 / 61.2 |  |
| 20 | infinity | 3.4 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 1.7654 | -1.68283E-05 | -5.2752E-07 | 1.57683E-08 | 1.96428E-10 | -1.275E-11 | 5.96697E-14 |
| 12 | -23.2064 | 8.06109E-05 | -4.63027E-08 | 1.72456E-08 | -1.29546E-10 | 2.62129E-12 | -1.39227E-13 |
| 18 | -0.66627 | 1.14311E-04 | -4.37988E-08 | -3.28207E-09 | 1.69368E-10 | -7.82685E-13 | -2.30831E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.179 | mm | 0.0247 | printed | lens table of Embodiment 1 lens table 503 in text.md |
| f_2 | focal length | position 2 | 31.422 | mm | 0.126 | printed | lens table of Embodiment 1 lens table 503 in text.md |
| f_3 | focal length | position 3 | 59.832 | mm | 0.239 | printed | lens table of Embodiment 1 lens table 503 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 31.593), `f_3`
  (calculated 60.3355). The patent means something else, or the number was misread.

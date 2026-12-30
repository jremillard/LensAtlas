# Zoom lens, 13 elements, 6.15 to 71.28 mm, f/2.88 to 3.55

- lens: US7864456B2/embodiment-1
- source: US7864456B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 6.15 to 71.28
- f_number: 2.88 to 3.55
- half_field_deg: 30.34 to 2.89
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including optical system". It has 13 elements and one aspheric surface. The focal length is 6.15 to
71.28 mm at f/2.88 to 3.55, with a half field of 30.34 to 2.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d14 | d20 | d21 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.15 | 2.88 | 30.34 | 0.8 | 25.61 | 9.13 | 1.1 | 3 | 9.09 | 0.784443 |
| 2 | 20.45 | 3.8 | 9.98 | 18.23 | 13.43 | 1.2 | 2.19 | 4.99 | 12.28 | 0.65498 |
| 3 | 71.28 | 3.55 | 2.89 | 31.76 | 1.29 | 2.48 | 4.98 | 5.92 | 6.87 | -0.802326 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.85 | 2 | 1.85 / 23 | element 1 |
| 2 | 31.416 | 0.99 | 1.6356 / 22.7 | element 2 |
| 3 | 40.451 | 0.05 | 1.5648 / 20 | element 3 |
| 4 | 37.918 | 4.41 | 1.4932 / 69.7 | element 4 |
| 5 | -323.443 | 0.15 | air |  |
| 6 | 33.43 | 3.1 | 1.7498 / 51.4 | element 5 |
| 7 | 151.878 | d7 | air |  |
| 8 | 57.767 | 0.9 | 1.8582 / 42.8 | element 6 |
| 9 | 8.856 | 3.82 | air |  |
| 10 | -30.42 | 0.75 | 1.6017 / 61.3 | element 7 |
| 11 | 24.07 | 0.79 | air |  |
| 12 | 16.552 | 1.89 | 1.9152 / 20.6 | element 8 |
| 13 | 50.082 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 7.672 | 2.81 | 1.5604 / 63.9 | element 9, asphere |
| 16 | 262.567 | 2.3 | air |  |
| 17 | 20.63 | 0.7 | 1.8167 / 31.9 | element 10 |
| 18 | 7.094 | 0.98 | air |  |
| 19 | 36.555 | 1.7 | 1.6129 / 60.7 | element 11 |
| 20 | -67.789 | d20 | air |  |
| 21 | infinity | d21 | air |  |
| 22 | 16.043 | 2.65 | 1.7753 / 50.2 | element 12 |
| 23 | -12.932 | 0.8 | 1.7103 / 29.1 | element 13 |
| 24 | 116.489 | d24 | air |  |
| 25 | infinity | 0.31 | 1.5443 / 70.6 |  |
| 26 | infinity | 0.5 | 1.494 / 75 |  |
| 27 | infinity | 0.8 | air |  |
| 28 | infinity | 0.5 | 1.4983 / 65.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.41923 | -6.0718E-05 | 7.5575E-08 | -2.3825E-08 | 4.7278E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.15 | mm | 0.0246 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 20.45 | mm | 0.0818 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 71.28 | mm | 0.285 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: d24 at position 3.** With the printed 6.87 the image lies 0.80 mm in front of surface
  29, inside the cover plates. At the other positions it lies 0.78 and 0.65 behind them. A space at
  position 3 is probably misprinted.

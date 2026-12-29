# Viewfinder, 5 elements, 9 to 16.2 mm, f/4

- lens: US5005955A/embodiment-5
- source: US5005955A
- example: Embodiment 5, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 9 to 16.2
- f_number: 4
- half_field_deg: 28.05 to 15.45
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder by Nikon Corporation from the patent "Keplerian zoom finder optical system". It has 5
elements and 2 aspheric surfaces. The focal length is 9 to 16.2 mm at f/4, with a half field of
28.05 to 15.45 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 9 | 4 | 28.05 | 6.7014 | 0.5268 |
| 2 | 16.2 | 4 | 15.45 | 0.6684 | 6.5387 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.418 | 1 | 1.49108 / 57.6 | element 1 |
| 2 | 4.089 | 1.3 | air | asphere |
| 3 | 5.657 | 1.8 | 1.49108 / 57.6 | element 2 |
| 4 | 12.286 | d4 | air |  |
| 5 | 6 | 2.6 | 1.49108 / 57.6 | element 3 |
| 6 | -20.38 | 1.6 | air |  |
| 7 | -6.474 | 1.8 | 1.49108 / 57.6 | element 4 |
| 8 | -6.332 | d8 | air | asphere |
| 9 | infinity | 18.4 | 1.49108 / 57.6 | element 5 |
| 10 | -12.277 | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3 | -1.893E-04 | 3.937E-05 | -7.224E-06 | 2.212E-07 |
| 8 | -0.45 | 9.159E-04 | 5.946E-05 | -2.361E-06 | 3.005E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 16.2 | mm | 0.0648 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

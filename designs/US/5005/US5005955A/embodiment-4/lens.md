# Viewfinder, 5 elements, 9 to 16.2 mm, f/4

- lens: US5005955A/embodiment-4
- source: US5005955A
- example: Embodiment 4, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 9 to 16.2
- f_number: 4
- half_field_deg: 28.1 to 15.65
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder by Nikon Corporation from the patent "Keplerian zoom finder optical system". It has 5
elements and 2 aspheric surfaces. The focal length is 9 to 16.2 mm at f/4, with a half field of 28.1
to 15.65 degrees. The table gives 2 positions.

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
| 1 | 9 | 4 | 28.1 | 7.0753 | 0.4408 |
| 2 | 16.2 | 4 | 15.65 | 1.1046 | 6.3958 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.237 | 1 | 1.49108 / 57.6 | element 1 |
| 2 | 3.912 | 1.3 | air | asphere |
| 3 | 5.985 | 1.8 | 1.49108 / 57.6 | element 2 |
| 4 | 16.103 | d4 | air |  |
| 5 | 5.165 | 2.6 | 1.49108 / 57.6 | element 3 |
| 6 | -72.796 | 1.2 | air |  |
| 7 | -12.279 | 1.8 | 1.49108 / 57.6 | element 4 |
| 8 | -11.056 | d8 | air | asphere |
| 9 | infinity | 18.7 | 1.49108 / 57.6 | element 5 |
| 10 | -10.5 | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3 | -3.526E-04 | 1.783E-05 | -7.944E-06 | 2.283E-07 |
| 8 | -0.45 | 1.77E-03 | 6.161E-05 | -7.563E-07 | 6.326E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 16.2 | mm | 0.0648 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

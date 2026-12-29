# Viewfinder, 4 elements, 12 to 28 mm, f/6

- lens: US5005955A/embodiment-1
- source: US5005955A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 12 to 28
- f_number: 6
- half_field_deg: 26.7 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder by Nikon Corporation from the patent "Keplerian zoom finder optical system". It has 4
elements and 2 aspheric surfaces. The focal length is 12 to 28 mm at f/6, with a half field of 26.7
to 11.7 degrees. The table gives 2 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 12 | 6 | 26.7 | 16.8145 | 26.261242 |
| 2 | 28 | 6 | 11.7 | 2.4144 | 42.260078 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.348 | 1.3 | 1.49108 / 57.6 | element 1 |
| 2 | 4.718 | 2.7 | air | asphere |
| 3 | 6.928 | 2.2 | 1.49108 / 57.6 | element 2 |
| 4 | 11.23 | d4 | air |  |
| 5 | 15.194 | 3.5 | 1.49108 / 57.6 | element 3 |
| 6 | -21.164 | 2.5 | air |  |
| 7 | -5.077 | 2 | 1.49108 / 57.6 | element 4 |
| 8 | -5.026 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5 | 7.952E-05 | 7.787E-06 | -3.41E-07 | 7.291E-09 |
| 8 | -0.43 | -6.904E-05 | 4.542E-06 | -4.642E-07 | 3.693E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

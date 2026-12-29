# Viewfinder, 3 elements, 10 to 18 mm, f/6.3

- lens: US5005955A/embodiment-2
- source: US5005955A
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10 to 18
- f_number: 6.3
- half_field_deg: 27.5 to 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder by Nikon Corporation from the patent "Keplerian zoom finder optical system". It has 3
elements and 2 aspheric surfaces. The focal length is 10 to 18 mm at f/6.3, with a half field of
27.5 to 15.7 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 |
|---|---|---|---|---|---|
| 1 | 10 | 6.3 | 27.5 | 11.8219 | 18.180304 |
| 2 | 18 | 6.3 | 15.7 | 4.5059 | 25.506384 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.48 | 1.3 | 1.49108 / 57.6 | element 1 |
| 2 | 6.213 | d2 | air | asphere |
| 3 | 8.162 | 3 | 1.49108 / 57.6 | element 2 |
| 4 | -24.126 | 2 | air |  |
| 5 | -4.062 | 2 | 1.49108 / 57.6 | element 3 |
| 6 | -3.977 | d6 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3 | -1.195E-04 | 4.145E-06 | -2.224E-07 | -2.478E-09 |
| 6 | 0 | 7.988E-04 | 1.329E-04 | -1.317E-05 | 9.13E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints "2107 = 55 to 31.4", read as the full field.
- The patent prints 27.9076 for the last space at 18 mm. The table above has the paraxial focus,
  25.5064.

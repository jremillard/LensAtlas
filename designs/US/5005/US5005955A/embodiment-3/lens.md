# Viewfinder, 5 elements, 11 to 20 mm, f/4

- lens: US5005955A/embodiment-3
- source: US5005955A
- example: Embodiment 3, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 11 to 20
- f_number: 4
- half_field_deg: 28.1 to 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder by Nikon Corporation from the patent "Keplerian zoom finder optical system". It has 5
elements and 2 aspheric surfaces. The focal length is 11 to 20 mm at f/4, with a half field of 28.1
to 15.3 degrees. The table gives 2 positions.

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
| 1 | 11 | 4 | 28.1 | 9.9 | 7.1166 |
| 2 | 20 | 4 | 15.3 | 1.2594 | 15.7087 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 190.445 | 1.3 | 1.49108 / 57.6 | element 1 |
| 2 | 5.199 | 2.5 | air | asphere |
| 3 | 6.58 | 2.2 | 1.49108 / 57.6 | element 2 |
| 4 | 9.594 | d4 | air |  |
| 5 | 13.608 | 3.5 | 1.49108 / 57.6 | element 3 |
| 6 | -13.439 | 2.4 | air |  |
| 7 | -4.6 | 2 | 1.49108 / 57.6 | element 4 |
| 8 | -4.634 | d8 | air | asphere |
| 9 | infinity | 18 | 1.49108 / 57.6 | element 5 |
| 10 | -15.223 | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.3 | 1.391E-04 | 1.74E-06 | -2.301E-07 | 7.127E-09 | 0 |
| 8 | -0.45 | -7.585E-05 | 1.068E-05 | -2.25E-06 | 1.44E-07 | -3.8E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

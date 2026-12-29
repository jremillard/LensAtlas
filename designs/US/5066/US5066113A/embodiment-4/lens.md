# Projection lens, 8 elements, 175.58 mm, f/1.25

- lens: US5066113A/embodiment-4
- source: US5066113A
- example: Embodiment 4, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 175.58
- f_number: 1.25
- half_field_deg: 25
- magnification: -0.0349
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Nikon Corporation from the patent "Projecting lens". It has 8 elements and 4
aspheric surfaces. The focal length is 175.58 mm at f/1.25, with a half field of 25 degrees. It is
used at a magnification of -0.0349.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 5279 from surface 1.
- Stop: 14.4 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.725 | 25 | 1.62286 / 60.1 | element 1 |
| 2 | 210.209 | 4.3 | air |  |
| 3 | 164.885 | 5 | 1.73432 / 28.1 | element 2 |
| 4 | 109.11 | 9.2 | air |  |
| 5 | 128 | 30.7 | 1.49354 / 57.2 | element 3, asphere |
| 6 | 138.61 | 43.4 | air | asphere |
| 7 | 140.352 | 44 | 1.62286 / 60.1 | element 4 |
| 8 | -118.003 | 7 | 1.81265 / 25.3 | element 5 |
| 9 | -182.421 | 6 | air |  |
| 10 | 130.036 | 10 | 1.73432 / 28.1 | element 6 |
| 11 | 109.807 | 22.5 | air |  |
| 12 | 562.17 | 22 | 1.49354 / 57.2 | element 7, asphere |
| 13 | -642 | 39 | air | asphere |
| 14 | -80.551 | 7 | 1.62409 / 36.1 | element 8 |
| 15 | infinity | 21 | 1.4349 / 56.3 |  |
| 16 | infinity | 7 | 1.53604 / 51.3 |  |
| 17 | infinity | 0.001994362 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | -6.745E-08 | 8.949E-12 | -7.054E-15 | 6.228E-19 |
| 6 | -0.1473 | 2.391E-09 | 1.816E-11 | -8.81E-15 | 1.054E-18 |
| 12 | -10.9 | -9.882E-09 | -1.06E-12 | -8.317E-15 | 7.785E-20 |
| 13 | 47.68 | 1.002E-07 | -2.191E-11 | -4.955E-16 | 3.893E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 175.58 | mm | 0.702 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints three settings, with the magnifications 25.25, 28.66 and 37.04. The lens is
  given at the second one, with the printed distance to the screen. The magnification and the last
  thickness are calculated from it.

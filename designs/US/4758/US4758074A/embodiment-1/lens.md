# Projection lens, 4 elements, 100 mm, f/1.05

- lens: US4758074A/embodiment-1
- source: US4758074A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.05
- half_field_deg: not given
- magnification: -0.061
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Minolta Camera Kabushiki Kaisha from the patent "Video projector lens system".
It has 4 elements and 2 aspheric surfaces. The focal length is 100 mm at f/1.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1790.41 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.39 | 17.01 | 1.491 / 57.8 | element 1, asphere |
| 2 | -442.62 | 26.94 | air |  |
| 3 | 304.12 | 5.47 | 1.592 / 30.9 | element 2 |
| 4 | 71.19 | 13.39 | air |  |
| 5 | 93.02 | 19.02 | 1.62 / 60.3 | element 3 |
| 6 | -96.62 | 48.74 | air |  |
| 7 | -42.13 | 3.45 | 1.491 / 57.8 | element 4, asphere |
| 8 | infinity | 4.14 | air |  |
| 9 | infinity | 10.35 | 1.536 / 50.7 | face plate |
| 10 | infinity | 0.402651 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.7062E-07 | -1.2549E-10 | -1.5711E-15 | 5.0902E-18 | -2.6165E-21 |
| 7 | 0 | 2.7073E-06 | -7.3863E-09 | 1.1481E-11 | -7.6826E-15 | 2.0436E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.061, like the distance of the
  image.

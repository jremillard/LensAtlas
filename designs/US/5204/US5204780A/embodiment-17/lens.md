# Reproduction lens, 3 elements, 180 mm, f/10

- lens: US5204780A/embodiment-17
- source: US5204780A
- example: Embodiment 17, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 180
- f_number: 10
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: program
- magnification: -1

## Description

A reproduction lens by Minolta Camera Kabushiki Kaisha from the patent "Lens system for a copying
machine". It has 3 elements and 2 aspheric surfaces. The focal length is 180 mm at f/10, with a half
field of 22.6 degrees, at a magnification of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 361.512 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.52 | 6.3 | 1.762 / 40.4 | element 1 |
| 2 | 101.79 | 2 | air |  |
| 3 | 401.88 | 2.5 | 1.584 / 31 | element 2 |
| 4 | 24.85 | 12.13 | air | asphere |
| 5 | 3839.51 | 4.81 | 1.4914 / 57.8 | element 3 |
| 6 | -71.24 | 332.663246 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 2.3755E-06 | 4.5129E-09 | 1.052E-16 | 5.3787E-18 | -4.2574E-15 | 8.2913E-17 | 4.0424E-19 |
| 6 | 0 | -4.6571E-06 | 7.9477E-08 | -1.2881E-09 | 7.4208E-12 | 1.3712E-19 | -9.3002E-17 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | lens table of Embodiment 17 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.5 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text says that the lens is used at -1x and that its half angle of view is then 22.6 degrees.
  The object distance is not printed; it is calculated from that magnification.

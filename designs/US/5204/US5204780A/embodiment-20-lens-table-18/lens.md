# Reproduction lens, 3 elements, 180 mm, f/10

- lens: US5204780A/embodiment-20-lens-table-18
- source: US5204780A
- example: Embodiment 20 lens table 18, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- f_number: 10
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Minolta Camera Kabushiki Kaisha from the patent "Lens system for a copying
machine". It has 3 elements and 2 aspheric surfaces. The focal length is 180 mm at f/10.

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

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.43 | 6.3 | 1.762 / 40.4 | element 1 |
| 2 | 112.27 | 2 | air |  |
| 3 | 425.45 | 3 | 1.584 / 31 | element 2 |
| 4 | 24.85 | 12.13 | air | asphere |
| 5 | -479.33 | 4.81 | 1.4914 / 57.8 | element 3 |
| 6 | -60.3 | 153.108583 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 2.9439E-06 | 4.6134E-09 | 1.0524E-16 | 5.2927E-18 | 1.9481E-14 | -2.7094E-16 | 1.0486E-18 |
| 6 | 0 | -4.945E-06 | 6.5343E-08 | -1.0859E-09 | 6.1344E-12 | 1.371E-19 | -7.3164E-17 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | lens table of Embodiment 20 lens table 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

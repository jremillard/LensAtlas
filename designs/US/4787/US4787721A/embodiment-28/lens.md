# Camera lens, 6 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-28
- source: US4787721A
- example: Embodiment 28, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
6 elements and one aspheric surface. The focal length is 100 mm at f/1.9, with a half field of 32
degrees.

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
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.403 | 12.56 | 1.7425 / 52.51 | element 1 |
| 2 | 132.774 | 4.8 | air |  |
| 3 | -149.674 | 4.82 | 1.76182 / 26.55 | element 2 |
| 4 | 116.804 | 6.43 | air |  |
| 5 | 1045.401 | 4.43 | 1.4914 / 57.82 | element 3, asphere |
| 6 | 157.516 | 2.99 | air |  |
| 7 | 70.073 | 9.07 | 1.6405 / 60.08 | element 4 |
| 8 | -102.031 | 12.59 | air |  |
| 9 | -1513.362 | 6.04 | 1.67003 / 47.15 | element 5 |
| 10 | -87.088 | 10.07 | air |  |
| 11 | -33.249 | 4.53 | 1.51763 / 53.47 | element 6 |
| 12 | -453.98 | 37.195856 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.3886E-06 | -3.8608E-10 | 9.7229E-13 | -1.1551E-15 | 6.6975E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 28 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is told once for the whole invention: about 64 degrees.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

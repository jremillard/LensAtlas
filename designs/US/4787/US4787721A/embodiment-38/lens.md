# Camera lens, 6 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-38
- source: US4787721A
- example: Embodiment 38, in text.md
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
| 1 | 45.61 | 9.66 | 1.7725 / 49.77 | element 1 |
| 2 | 99.085 | 7.5 | air |  |
| 3 | -88.435 | 4.47 | 1.70055 / 30.11 | element 2 |
| 4 | 69.682 | 6 | air |  |
| 5 | 63.998 | 11.04 | 1.6968 / 56.47 | element 3 |
| 6 | -250.538 | 0.52 | air |  |
| 7 | 266.168 | 8.01 | 1.4914 / 57.82 | element 4, asphere |
| 8 | -100.201 | 12.55 | air |  |
| 9 | 236.635 | 8.01 | 1.67003 / 47.15 | element 5 |
| 10 | -190.135 | 10.07 | air |  |
| 11 | -33.693 | 4.52 | 1.4914 / 57.82 | element 6 |
| 12 | -795.81 | 37.754285 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -8.7085E-07 | 8.3663E-10 | -1.3529E-12 | 8.5364E-16 | -1.9936E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 38 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is told once for the whole invention: about 64 degrees.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

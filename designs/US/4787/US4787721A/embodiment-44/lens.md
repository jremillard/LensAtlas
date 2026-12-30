# Camera lens, 5 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-44
- source: US4787721A
- example: Embodiment 44, in text.md
- type: camera lens
- elements: 5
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
5 elements and one aspheric surface. The focal length is 100 mm at f/1.9, with a half field of 32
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
| 1 | 60 | 6 | 1.4914 / 57.82 | element 1, asphere |
| 2 | 65 | 1.5 | air |  |
| 3 | 58.393 | 10.8 | 1.7725 / 49.77 | element 2 |
| 4 | 152.755 | 4.86 | air |  |
| 5 | -173.605 | 5 | 1.75 / 25.14 | element 3 |
| 6 | 86.286 | 10.01 | air |  |
| 7 | 72.999 | 11.69 | 1.6968 / 56.47 | element 4 |
| 8 | -80.681 | 35.17 | air |  |
| 9 | -28.954 | 5 | 1.4914 / 57.82 | element 5 |
| 10 | -65.203 | 30.054947 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -8.4228E-07 | -4.6386E-10 | -1.4611E-13 | -4.6427E-16 | 5.1543E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 44 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is told once for the whole invention: about 64 degrees.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

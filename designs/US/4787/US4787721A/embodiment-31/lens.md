# Camera lens, 5 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-31
- source: US4787721A
- example: Embodiment 31, in text.md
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
| 1 | 55.769 | 13.92 | 1.7885 / 45.68 | element 1 |
| 2 | 328.197 | 2.9 | air |  |
| 3 | -280.652 | 2.57 | 1.80518 / 25.43 | element 2 |
| 4 | 78.003 | 7.97 | air |  |
| 5 | -2738.675 | 4.97 | 1.4914 / 57.82 | element 3, asphere |
| 6 | 4958.34 | 11.8 | air |  |
| 7 | 279.463 | 12.69 | 1.67 / 57.07 | element 4 |
| 8 | -51.191 | 38.28 | air |  |
| 9 | -58.836 | 7.98 | 1.58144 / 40.89 | element 5 |
| 10 | 923.497 | 25.071662 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -3.7375E-06 | -1.9204E-09 | 7.7222E-13 | -2.4919E-15 | 1.0055E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 31 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is told once for the whole invention: about 64 degrees.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

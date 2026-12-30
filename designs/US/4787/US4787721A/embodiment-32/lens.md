# Camera lens, 5 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-32
- source: US4787721A
- example: Embodiment 32, in text.md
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
| 1 | 48.188 | 12.19 | 1.713 / 53.93 | element 1 |
| 2 | 137.794 | 4.79 | air |  |
| 3 | -130.468 | 4.3 | 1.75 / 25.14 | element 2 |
| 4 | 197.441 | 6.48 | air |  |
| 5 | -644.654 | 4.2 | 1.4914 / 57.82 | element 3 |
| 6 | 218.575 | 4.79 | air | asphere |
| 7 | 69.998 | 12 | 1.6968 / 56.47 | element 4 |
| 8 | -95.853 | 33.71 | air |  |
| 9 | -29.921 | 5.02 | 1.52584 / 52.06 | element 5 |
| 10 | -70.477 | 28.545546 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.4655E-06 | 2.633E-10 | 3.1945E-13 | -9.0916E-17 | -1.0538E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 32 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is told once for the whole invention: about 64 degrees.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

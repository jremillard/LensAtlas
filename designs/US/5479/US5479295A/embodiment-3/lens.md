# Zoom lens, 6 elements, 36.2 mm, f/3.7

- lens: US5479295A/embodiment-3
- source: US5479295A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.2
- f_number: 3.7
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 6 elements and one
aspheric surface. The focal length is 36.2 mm at f/3.7, with a half field of 30.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.8343 | 2.01 | 1.72 / 50.2 | element 1 |
| 2 | 35.7591 | 1.26 | air |  |
| 3 | -18.5943 | 2.51 | 1.79668 / 45.4 | element 2 |
| 4 | 15.9902 | 5.27 | 1.5186 / 70 | element 3 |
| 5 | -18.4406 | 0.13 | air |  |
| 6 | 53.3043 | 2.64 | 1.61272 / 58.5 | element 4 |
| 7 | -24.0702 | 2 | air |  |
| 8 | infinity | 13.3801 | air | stop |
| 9 | -26.5375 | 2.51 | 1.73077 / 40.5 | element 5, asphere |
| 10 | -20.4058 | 5.4 | air |  |
| 11 | -11.9331 | 1.51 | 1.67025 / 57.5 | element 6 |
| 12 | -61.9007 | 7.922871 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 9 | -2.675 | 1.653E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.2 | mm | 0.145 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 7.9239 | mm | 0.0317 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.

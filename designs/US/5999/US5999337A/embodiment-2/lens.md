# Camera lens, 7 elements, 5.45 mm, f/2.8

- lens: US5999337A/embodiment-2
- source: US5999337A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.45
- f_number: 2.8
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Lens system for electronic
photography". It has 7 elements and 2 aspheric surfaces. The focal length is 5.45 mm at f/2.8, with
a half field of 33.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.663 | 1.2 | 1.6691 / 55.4 | element 1, asphere |
| 2 | 4.483 | 1.34 | air |  |
| 3 | 12.268 | 1.1 | 1.69895 / 30.1 | element 2 |
| 4 | 3.752 | 1.39 | air |  |
| 5 | 11.306 | 1.93 | 1.84666 / 23.8 | element 3 |
| 6 | -26.325 | 1.56 | air |  |
| 7 | infinity | 2.7 | air | stop in the patent, stop |
| 8 | -12.947 | 2.36 | 1.7725 / 49.6 | 7 in the patent, element 4 |
| 9 | -5.83 | 0.18 | air | 8 in the patent |
| 10 | 18.093 | 3.08 | 1.60311 / 60.7 | 9 in the patent, element 5 |
| 11 | -5.743 | 1.2 | 1.84666 / 23.8 | 10 in the patent, element 6 |
| 12 | 211.464 | 0.26 | air | 11 in the patent |
| 13 | 14.228 | 2.11 | 1.755 / 45.5 | 12 in the patent, element 7, asphere |
| 14 | -39.9 | 3.59 | air | 13 in the patent |
| 15 | infinity | 5 | 1.51633 / 64.1 | 14 in the patent |
| 16 | infinity | 0.001351 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.8167E-04 | 3.4114E-06 | 3.2663E-07 |
| 13 | -1 | -2.8E-04 | 4.6148E-06 | -2.2529E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 6.89 | mm | 0.0276 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Camera lens, 11 elements, 24.55 mm, f/1.45

- lens: US10281735B2/embodiment-3
- source: US10281735B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.55
- f_number: 1.45
- half_field_deg: 41.39
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
incorporating the same". It has 11 elements and 2 aspheric surfaces. The focal length is 24.55 mm at
f/1.45, with a half field of 41.39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.39 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.645 | 2.99 | 1.83481 / 42.7 | element 1 |
| 2 | 27.012 | 8 | air |  |
| 3 | 117.341 | 3 | 1.58313 / 59.4 | element 2 |
| 4 | 23.272 | 5.95 | air | asphere |
| 5 | 45.007 | 5.97 | 1.883 / 40.8 | element 3 |
| 6 | -181.809 | 3.69 | air |  |
| 7 | 37.305 | 4.8 | 1.83481 / 42.7 | element 4 |
| 8 | -220.69 | 1.9 | 1.497 / 81.5 | element 5 |
| 9 | 18.219 | 5.66 | air |  |
| 10 | -50.884 | 1.4 | 1.65412 / 39.7 | element 6 |
| 11 | 108.422 | 0.15 | air |  |
| 12 | 27.172 | 7.64 | 1.497 / 81.5 | element 7 |
| 13 | -35.855 | 3 | air |  |
| 14 | infinity | 7.09 | air | stop |
| 15 | -17.372 | 3.73 | 1.804 / 46.6 | element 8 |
| 16 | -15.383 | 2.15 | 1.80518 / 25.4 | element 9 |
| 17 | -54.381 | 0.25 | air |  |
| 18 | 77.012 | 8.89 | 1.5924 / 68.3 | element 10 |
| 19 | -29.139 | 0.25 | air |  |
| 20 | -146.547 | 4.6 | 1.804 / 46.6 | element 11, asphere |
| 21 | -37.218 | 38.013331 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -7.07218E-06 | -1.52849E-08 | 1.49643E-11 | -7.71857E-14 |
| 20 | 0 | -1.18658E-05 | -2.84003E-09 | -1.17097E-11 | -7.45942E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.55 | mm | 0.0982 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.01 | mm | 0.152 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.

# Camera lens, 11 elements, 24.6 mm, f/1.5

- lens: US8203793B2/example-5
- source: US8203793B2
- example: Example 5, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 24.6
- f_number: 1.5
- half_field_deg: 41.33
- wavelength_um: 0.4358
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 11 elements and one aspheric surface. The focal length is 24.6 mm at
f/1.5, with a half field of 41.33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.33 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.467 | 2.8 | 1.83481 / 42.7 | element 1 |
| 2 | 36.54 | 6.05 | air |  |
| 3 | 73.179 | 2.3 | 1.741 / 52.6 | element 2 |
| 4 | 38.849 | 7.74 | air |  |
| 5 | 1019.549 | 5.62 | 1.6779 / 50.7 | element 3 |
| 6 | -71.829 | 3.59 | air |  |
| 7 | 45.089 | 5.15 | 1.84666 / 23.8 | element 4 |
| 8 | -484.645 | 1.7 | 1.497 / 81.5 | element 5 |
| 9 | 20.567 | 7 | air |  |
| 10 | infinity | 5.13 | air |  |
| 11 | 27.168 | 6.21 | 1.755 / 52.3 | element 6 |
| 12 | -58.056 | 0.15 | air |  |
| 13 | -7849.793 | 1.61 | 1.84666 / 23.8 | element 7 |
| 14 | 36.282 | 5.1 | air |  |
| 15 | infinity | 5.26 | air | stop |
| 16 | -15.475 | 1.5 | 1.84666 / 23.8 | element 8 |
| 17 | 84.296 | 3.77 | 1.755 / 52.3 | element 9 |
| 18 | -47.177 | 0.15 | air | asphere |
| 19 | -463.672 | 7.53 | 1.6516 / 58.5 | element 10 |
| 20 | -20.922 | 0.15 | air |  |
| 21 | -145.877 | 3.85 | 1.745 / 26 | element 11 |
| 22 | -32.355 | 37.955509 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 18 | 0 | 2.60951E-05 | 1.64693E-08 | -1.72517E-10 | 3.58053E-13 | -4.95966E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.6 | mm | 0.0984 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.96 | mm | 0.152 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

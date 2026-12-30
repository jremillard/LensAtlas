# Zoom lens, 5 elements, 4.5 mm, f/3.5

- lens: US7177096B2/embodiment-1
- source: US7177096B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 3.5
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 4.5 mm at f/3.5, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125 | 0.6 | 1.78619 / 47.8 | element 1 |
| 2 | 3.446 | 0.98 | air |  |
| 3 | 6.162 | 1 | 1.60585 / 27 | element 2, asphere |
| 4 | 50.043 | 6.99 | air | asphere |
| 5 | 3.42 | 1.46 | 1.77671 / 48.1 | element 3 |
| 6 | -5.541 | 1.19 | 1.834 / 32.4 | element 4 |
| 7 | 3.176 | 0.38 | air |  |
| 8 | 2.489 | 1.37 | 1.6626 / 55.2 | element 5, asphere |
| 9 | 6.55 | 4.3 | air | asphere |
| 10 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 11 | infinity | 1.091807 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 7.9607E-04 | -1.0315E-04 | 7.3872E-06 |
| 4 | 0 | -7.9657E-04 | -1.6435E-04 | 0 |
| 8 | 0 | -3.4487E-05 | -5.6528E-04 | 0 |
| 9 | 0 | 1.732E-02 | 2.6085E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.04 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.09181). The
  patent means something else, or the number was misread.

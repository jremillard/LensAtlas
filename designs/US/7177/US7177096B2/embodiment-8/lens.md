# Zoom lens, 5 elements, 4.6 mm, f/3.5

- lens: US7177096B2/embodiment-8
- source: US7177096B2
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 3.5
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 4.6 mm at f/3.5, with a half field of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.883 / 40.8 | element 1 |
| 2 | 3.952 | 1.15 | air |  |
| 3 | 9.514 | 0.87 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 219.244 | 8.57 | air | asphere |
| 5 | 3.595 | 0.99 | 1.834 / 45.2 | element 3, asphere |
| 6 | 125 | 1.24 | 1.83392 / 28.3 | element 4 |
| 7 | 2.946 | 1.6 | 1.58636 / 60.9 | element 5 |
| 8 | 17.684 | 5.1 | air | asphere |
| 9 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 10 | infinity | 1.350715 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 4.5858E-04 | -1.1575E-04 | 4.328E-06 |
| 4 | 0 | -6.1915E-04 | -1.2546E-04 | 0 |
| 5 | 0 | -2.0734E-04 | -3.1329E-05 | 0 |
| 8 | 0 | 8.7631E-03 | 1.6974E-03 | 2.2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.04 | mm | 0.006 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.35072). The
  patent means something else, or the number was misread.

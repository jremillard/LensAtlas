# Zoom lens, 12 elements, 56.1 to 194 mm, f/3.77 to 5.65

- lens: US7123422B2/example-1
- source: US7123422B2
- example: Example 1, table 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 56.1 to 194
- f_number: 3.77 to 5.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 12 elements and 1
aspheric surface. The focal length is 56.1 to 194 mm at f/3.77 to 5.65. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d8 | d22 |
|---|---|---|---|---|---|
| 1 | 56.1 | 3.77 | 2.69845 | 20.72462 | 38.6396 |
| 2 | 194 | 5.65 | 35.06858 | 1.41745 | 60.88203 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.76982 | 1.4 | 1.7552 | element 1 |
| 2 | 32.50521 | 7.04573 | 1.51633 | element 2 |
| 3 | -271.1262 | d3 | air |  |
| 4 | -157.80021 | 2.96408 | 1.84666 | element 3 |
| 5 | -26.46083 | 1.2 | 1.6968 | element 4 |
| 6 | 64.36653 | 2.18329 | air |  |
| 7 | -31.31715 | 1.2 | 1.7725 | element 5 |
| 8 | 205.51186 | d8 | air |  |
| 9 | 60.09702 | 4.70821 | 1.497 | element 6 |
| 10 | -45.92341 | 0.8 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 79.82689 | 5.8175 | 1.603001 | element 7 |
| 13 | -23.88946 | 1.2 | 1.80384 | element 8 |
| 14 | 135 | 0 | 10001 | diffractive layer |
| 15 | 135 | 0.1 | air | asphere |
| 16 | 20.1732 | 4.36498 | 1.603001 | element 9 |
| 17 | 74.08164 | 11.31532 | air |  |
| 18 | 24.5228 | 2.30769 | 1.804109 | element 10 |
| 19 | 11.12758 | 5.4574 | 1.60342 | element 11 |
| 20 | -36.77551 | 1.76134 | air |  |
| 21 | -16.78364 | 2 | 1.748099 | element 12 |
| 22 | 92.83962 | d22 | air | to the image |

Materials are given by their refractive index at the d line.

Refractive index at both printed lines (g is the g line):

| material | 0.5876 um | 0.4358 um |
|---|---|---|
| element 1 | 1.7552 | 1.7915 |
| element 2 | 1.51633 | 1.52621 |
| element 3 | 1.84666 | 1.89419 |
| element 4 | 1.6968 | 1.71234 |
| element 5 | 1.7725 | 1.79197 |
| element 6 | 1.497 | 1.50451 |
| element 7 | 1.603 | 1.61437 |
| element 8 | 1.80384 | 1.83464 |
| diffractive layer | 10001 | 7418.69 |
| element 9 | 1.603 | 1.61437 |
| element 10 | 1.80411 | 1.82581 |
| element 11 | 1.60342 | 1.62381 |
| element 12 | 1.7481 | 1.76589 |

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 15 | 0 | -3.5E-09 | -8.4282E-12 | -7.5989E-14 | -1.17E-15 | 5.9223E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.1 | mm | 0.224 | printed | Example 1, table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.6396 | mm | 0.1 | printed | Example 1, table 2 in text.md |
| f_2 | focal length | position 2 | 194 | mm | 0.776 | printed | Example 1, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The diffractive surface is written the way of the patent: as a zero-thickness layer of index 10001
  at the d line (ultra-high index method), whose second face is an asphere with a tiny difference in
  shape.
- The patent prints the indices at the d and g lines and no Abbe numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.

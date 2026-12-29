# Zoom lens, 14 elements, 108.8 to 163.4 mm, f/3.6 to 4.5

- lens: US5781349A/example-4
- source: US5781349A
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 108.8 to 163.4
- f_number: 3.6 to 4.5
- half_field_deg: 22.5 to 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and 2 aspheric
surfaces. The focal length is 108.8 to 163.4 mm at f/3.6 to 4.5, with a half field of 22.5 to 15.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d28 |
|---|---|---|---|---|---|
| 1 | 108.8 | 3.6 | 22.5 | 27.91 | 201.231927 |
| 2 | 136.1 | not given | not given | 13.18 | 235.780689 |
| 3 | 163.4 | 4.5 | 15.4 | 3.37 | 270.337218 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.79 | 5 | 1.51633 / 64.2 | element 1, asphere |
| 2 | 49.5 | 20.57 | air |  |
| 3 | 94.29 | 3.7 | 1.51633 / 64.2 | element 2 |
| 4 | 53.24 | 5.2 | air |  |
| 5 | 51.82 | 8.1 | 1.51633 / 64.2 | element 3 |
| 6 | 156.15 | 3.15 | air |  |
| 7 | -566.78 | 2.35 | 1.51633 / 64.2 | element 4 |
| 8 | 114.71 | 28.86 | air |  |
| 9 | -44.22 | 2.3 | 1.60311 / 60.7 | element 5 |
| 10 | 130.11 | 0.27 | air |  |
| 11 | 147.84 | 6.7 | 1.834 / 37.2 | element 6 |
| 12 | -129.68 | d12 | air |  |
| 13 | 2232.65 | 5.25 | 1.51633 / 64.2 | element 7 |
| 14 | -156.23 | 4.53 | air |  |
| 15 | -54.55 | 2.7 | 1.62299 / 58.2 | element 8 |
| 16 | -74.79 | 0.2 | air |  |
| 17 | 74.79 | 12.4 | 1.48749 / 70.2 | element 9 |
| 18 | -118.72 | 18.44 | air |  |
| 19 | -104.94 | 2.3 | 1.7859 / 44.2 | element 10 |
| 20 | 142.25 | 1.21 | air |  |
| 21 | 253 | 9.5 | 1.48749 / 70.2 | element 11 |
| 22 | -66.51 | 3.39 | air |  |
| 23 | -58.58 | 2.9 | 1.7859 / 44.2 | element 12 |
| 24 | -158.79 | 0.2 | air |  |
| 25 | 774.64 | 8.7 | 1.497 / 81.6 | element 13 |
| 26 | -81.74 | 0.2 | air |  |
| 27 | 800.46 | 7.05 | 1.48749 / 70.2 | element 14 |
| 28 | -110 | d28 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.8253 | 2.505E-07 | 4.381E-12 | 8.135E-14 | -4.999E-17 | 1.856E-20 |
| 28 | -0.6804 | 5.32E-07 | 2.211E-10 | -2.379E-13 | 1.987E-16 | -5.833E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 108.8 | mm | 0.435 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 136.1 | mm | 0.544 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 163.4 | mm | 0.654 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

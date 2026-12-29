# Zoom lens, 14 elements, 109.16 to 163.74 mm, f/3.6 to 4.5

- lens: US5781349A/example-7
- source: US5781349A
- example: Example 7, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 109.16 to 163.74
- f_number: 3.6 to 4.5
- half_field_deg: 22.4 to 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and 2 aspheric
surfaces. The focal length is 109.16 to 163.74 mm at f/3.6 to 4.5, with a half field of 22.4 to 15.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d29 |
|---|---|---|---|---|---|
| 1 | 109.16 | 3.6 | 22.4 | 43.99 | 187.665219 |
| 2 | 136.45 | not given | not given | 26.95 | 216.468008 |
| 3 | 163.74 | 4.5 | 15.4 | 15.58 | 245.298809 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 536.79 | 5.12 | 1.51633 / 64.2 | element 1 |
| 2 | -1536.51 | 0.2 | air |  |
| 3 | 117.25 | 4.5 | 1.60311 / 60.7 | element 2 |
| 4 | 61.61 | 5.95 | air |  |
| 5 | 90.81 | 13.18 | 1.51633 / 64.2 | element 3, asphere |
| 6 | -427.89 | 16.68 | air |  |
| 7 | 207.06 | 3 | 1.60311 / 60.7 | element 4 |
| 8 | 36.39 | 13.51 | air |  |
| 9 | -59.95 | 2.8 | 1.60311 / 60.7 | element 5 |
| 10 | 320.32 | 0.2 | air |  |
| 11 | 83.62 | 4.96 | 1.834 / 37.2 | element 6 |
| 12 | 2522.71 | d12 | air |  |
| 13 | infinity | 4.3 | air | stop |
| 14 | 273.13 | 5.46 | 1.6968 / 55.5 | element 7 |
| 15 | -202.55 | 3.87 | air |  |
| 16 | -59.08 | 3 | 1.7859 / 44.2 | element 8 |
| 17 | -75.05 | 0.52 | air |  |
| 18 | 114.91 | 5.53 | 1.51823 / 59 | element 9, asphere |
| 19 | -436.85 | 15.77 | air |  |
| 20 | -161.3 | 2.97 | 1.8061 / 41 | element 10 |
| 21 | 109.11 | 2.02 | air |  |
| 22 | 106.68 | 8.62 | 1.497 / 81.6 | element 11 |
| 23 | -133.59 | 0.2 | air |  |
| 24 | 287.05 | 2.97 | 1.834 / 37.2 | element 12 |
| 25 | 128.21 | 3.4 | air |  |
| 26 | -3067.63 | 5.65 | 1.51633 / 64.2 | element 13 |
| 27 | -93.98 | 0.13 | air |  |
| 28 | -845.75 | 5.64 | 1.51633 / 64.2 | element 14 |
| 29 | -102.21 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.09936 | 8.342E-09 | -1.715E-11 | -1.296E-15 | -3.102E-19 |
| 18 | -2.984 | 8.658E-08 | 1.153E-11 | 4.377E-15 | -3.353E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 109.16 | mm | 0.437 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 136.45 | mm | 0.546 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 163.74 | mm | 0.655 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the two last columns of the table of spaces in the wrong order: D12 is 43.99,
  15.58, 26.95 for the focal lengths 109.16, 136.45 and 163.74. With 26.95 and 15.58 the printed
  focal lengths follow.

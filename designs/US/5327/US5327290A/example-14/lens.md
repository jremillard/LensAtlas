# Zoom lens, 2 elements, 39.3 to 68.2 mm, f/4.1 to 7.1

- lens: US5327290A/example-14
- source: US5327290A
- example: Example 14, in text.md
- type: zoom lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 68.2
- f_number: 4.1 to 7.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 2 elements and 4 aspheric surfaces. The focal length is 39.3 to 68.2 mm at f/4.1 to 7.1. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 39.3 | 4.1 | not given | 21.499 | 12.120889 |
| 2 | 51.8 | 5.4 | not given | 12.608 | 31.397719 |
| 3 | 68.2 | 7.1 | not given | 5.855 | 56.775208 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.475 | 8.263 | 1.4931 / 83.58 | element 1, asphere |
| 2 | -12.028 | d2 | air | asphere |
| 3 | -40.542 | 2.995 | 1.60565 / 37.81 | element 2, asphere |
| 4 | 101.485 | d4 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.5236 | -1.3828E-04 | -7.8691E-07 | -6.4135E-08 | 3.8756E-10 | 2.1312E-12 |
| 2 | 0.5669 | 4.7838E-05 | -4.171E-07 | -4.0966E-09 | 4.0273E-12 | 2.179E-12 |
| 3 | 1.8727 | 4.211E-05 | -4.0939E-07 | 3.0581E-09 | -4.4886E-11 | 1.6107E-13 |
| 4 | 5.4106 | 1.5045E-05 | 2.1081E-07 | -3.471E-09 | 1.113E-11 | -9.1588E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 51.8 | mm | 0.207 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 68.2 | mm | 0.273 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

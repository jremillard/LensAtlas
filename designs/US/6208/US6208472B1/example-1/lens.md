# Zoom lens, 5 elements, 3.75 to 8.55 mm, f/2.8

- lens: US6208472B1/example-1
- source: US6208472B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.75 to 8.55
- f_number: 2.8
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Lens drive control device and image pickup
apparatus having the same". It has 5 elements and 2 aspheric surfaces. The focal length is 3.75 to
8.55 mm at f/2.8, with a half field of 32.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d1 | d4 | d5 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.75 | 2.8 | 32.4 | 1 | 11.74 | 6.69 | 2 | 2.996169 |
| 2 | 8.55 | 2.8 | not given | 2 | 2.17 | 2.61 | 5.62 | 3.000322 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 205.814 | d1 | 1.7433 / 49.2 | element 1 |
| 2 | 3.621 | 1.35 | air | asphere |
| 3 | 6.37 | 2.1 | 1.64769 / 33.8 | element 2 |
| 4 | 46.696 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 4.88 | 2.2 | 1.834 / 37.2 | element 3 |
| 7 | -76.972 | 0.18 | air |  |
| 8 | -20.357 | 1.6 | 1.84666 / 23.8 | element 4 |
| 9 | 3.588 | 0.11 | air |  |
| 10 | 3.929 | 1.9 | 1.73077 / 40.6 | element 5 |
| 11 | -84.003 | d11 | air | asphere |
| 12 | infinity | 3.1 | 1.51633 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -1.06318 | 1.10799E-03 | -3.27073E-06 |
| 11 | -206.156 | 2.51718E-03 | 1.5E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.75 | mm | 0.015 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.55 | mm | 0.0342 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

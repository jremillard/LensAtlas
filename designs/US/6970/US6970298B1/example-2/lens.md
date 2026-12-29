# Zoom lens, 8 elements, 5.99 to 20.1 mm, f/2.88 to 5.5

- lens: US6970298B1/example-2
- source: US6970298B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.99 to 20.1
- f_number: 2.88 to 5.5
- half_field_deg: 37.2 to 12.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image capture apparatus
having the same". It has 8 elements and 2 aspheric surfaces. The focal length is 5.99 to 20.1 mm at
f/2.88 to 5.5, with a half field of 37.2 to 12.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.99 | 2.88 | 37.2 | 24.49 | 4.76 | 5.92 | 0.489308 |
| 2 | 13.28 | not given | not given | 7.19 | 3.78 | 14.71 | 0.497252 |
| 3 | 20.1 | 5.5 | 12.75 | 2.55 | 4 | 22.31 | 0.502536 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.965 | 1.7 | 1.87 / 40 | element 1 |
| 2 | 10.628 | 2.32 | air | asphere |
| 3 | 57.663 | 1 | 1.882997 / 40.8 | element 2 |
| 4 | 8.59 | 2.63 | air |  |
| 5 | 13.491 | 2.5 | 1.84666 / 23.9 | element 3 |
| 6 | 57.555 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 7.853 | 2.5 | 1.51633 / 64.1 | element 4 |
| 9 | -55.428 | 0.62 | air |  |
| 10 | 10.26 | 3.26 | 1.73077 / 40.5 | element 5, asphere |
| 11 | -11.083 | 0.7 | 1.72825 / 28.5 | element 6 |
| 12 | 5.406 | d12 | air |  |
| 13 | 28.838 | 1.3 | 1.48749 / 70.2 | element 7 |
| 14 | -41.508 | d14 | air |  |
| 15 | 23.5 | 1.8 | 1.51633 / 64.1 | element 8 |
| 16 | -46.053 | 0.7 | air |  |
| 17 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.09983 | 3.44778E-05 | -1.09453E-06 | -1.35822E-09 | -5.58071E-11 |
| 10 | -1.2907 | -1.22161E-04 | -5.18865E-06 | -1.20943E-07 | -6.56441E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.99 | mm | 0.024 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 13.28 | mm | 0.0531 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 20.1 | mm | 0.0804 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

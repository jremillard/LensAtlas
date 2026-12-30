# Zoom lens, 7 elements, 5.97 to 22.74 mm, f/2.86 to 5.67

- lens: US7227696B1/example-4
- source: US7227696B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 22.74
- f_number: 2.86 to 5.67
- half_field_deg: 29.3 to 8.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 5.97 to 22.74 mm at f/2.86
to 5.67, with a half field of 29.3 to 8.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.86 | 29.3 | 21.09 | 8.43 | 1.66 | 0.89113 |
| 2 | 14.34 | not given | not given | 5.42 | 16.48 | 1.61 | 0.890449 |
| 3 | 22.74 | 5.67 | 8.4 | 1.29 | 24.54 | 1.56 | 0.880035 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.446 | 1.1 | 1.84862 / 40 | element 1 |
| 2 | 5.767 | 1.8 | air | asphere |
| 3 | 9.925 | 2.15 | 1.84666 / 23.9 | element 2 |
| 4 | 29.579 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.514 | 1.94 | 1.80447 / 40.9 | element 3, asphere |
| 7 | 7.346 | 0.5 | 1.805181 / 25.4 | element 4 |
| 8 | 3.862 | 0.83 | air |  |
| 9 | 9.83 | 0.5 | 2.00069 / 25.5 | element 5 |
| 10 | 5.617 | 1.8 | 1.772499 / 49.6 | element 6 |
| 11 | -35.305 | d11 | air |  |
| 12 | 11.291 | 1.5 | 1.48749 / 70.2 | element 7 |
| 13 | 41.848 | d13 | air |  |
| 14 | infinity | 1.4 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.1649 | 9.93336E-04 | -1.17902E-05 | 1.9074E-07 | -1.73113E-09 |
| 6 | -0.423647 | 2.25574E-04 | 6.70937E-06 | 5.69112E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 14.34 | mm | 0.0574 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 22.74 | mm | 0.091 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Zoom lens, 14 elements, 16.48 to 31.01 mm, f/4.32 to 5.86

- lens: US8830592B2/example-9
- source: US8830592B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 31.01
- f_number: 4.32 to 5.86
- half_field_deg: 53.87 to 34.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging apparatus, and method for
manufacturing zoom lens". It has 14 elements and 3 aspheric surfaces. The focal length is 16.48 to
31.01 mm at f/4.32 to 5.86, with a half field of 53.87 to 34.68 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d25 |
|---|---|---|---|---|---|
| 1 | 16.48 | 4.32 | 53.87 | 22.83854 | 38.297299 |
| 2 | 24.92 | 5.19 | 40.72 | 7.47382 | 52.964565 |
| 3 | 31.01 | 5.86 | 34.68 | 1.5726 | 63.564733 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.1913 | 3 | 1.74443 / 49.53 | element 1, asphere |
| 2 | 15.6782 | 11 | air | asphere |
| 3 | 410.4013 | 3 | 1.713 / 53.89 | element 2 |
| 4 | 206.9456 | 4.5 | air | asphere |
| 5 | -89.1834 | 2 | 1.816 / 46.63 | element 3 |
| 6 | 15.1616 | 7.5 | 1.60342 / 38.02 | element 4 |
| 7 | 40.8243 | 0.1 | air |  |
| 8 | 26.8914 | 5.5 | 1.71736 / 29.52 | element 5 |
| 9 | -157.9244 | d9 | air |  |
| 10 | 46.8881 | 1 | 1.804 / 46.58 | element 6 |
| 11 | 16.8336 | 2.5 | 1.5168 / 64.12 | element 7 |
| 12 | 141.4373 | 0.1 | air |  |
| 13 | 25.7582 | 2.5 | 1.49782 / 82.56 | element 8 |
| 14 | 353.5585 | 6 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 29.4255 | 2.5 | 1.49782 / 82.56 | element 9 |
| 17 | -63.3534 | 4.6 | air |  |
| 18 | -51.5779 | 8 | 1.744 / 44.79 | element 10 |
| 19 | -65.0596 | 2 | air |  |
| 20 | -78.0641 | 1 | 1.755 / 52.29 | element 11 |
| 21 | 17.778 | 5 | 1.51823 / 58.89 | element 12 |
| 22 | -21.404 | 0.1 | air |  |
| 23 | -67.906 | 5.5 | 1.49782 / 82.56 | element 13 |
| 24 | -12.6974 | 1 | 1.83481 / 42.72 | element 14 |
| 25 | -31.7192 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 16.6085 | 1.79431E-06 | 6.80079E-10 | -1.86415E-13 | -8.67549E-16 | 1.6129E-18 |
| 2 | -1.2161 | -7.04903E-06 | -1.23127E-08 | -1.85973E-11 | -5.29912E-14 | 2.795E-16 |
| 4 | -1 | 2.47716E-05 | 2.95962E-08 | -1.5856E-13 | -1.5856E-13 | -2.042E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.297 | mm | 0.153 | printed | lens table of Example 9 in text.md |
| ih_1 | image height of the chief ray, magnitude | 53.87 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 24.92 | mm | 0.0997 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.964 | mm | 0.212 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 31.01 | mm | 0.124 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.565 | mm | 0.254 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 4: the patent prints the same number, -1.58560E-13, for A8 and A10. A8 is probably a
  misprint: the other examples have 1.3E-10 to 1.7E-10, and with about 1.3E-10 the lens is sharp at
  the edge of the field at every position. As printed, the edge at position 1 is not sharp and the
  image height does not follow. The printed number is kept.

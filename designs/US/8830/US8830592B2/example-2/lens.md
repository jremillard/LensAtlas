# Zoom lens, 14 elements, 16.48 to 29.1 mm, f/4.41 to 5.88

- lens: US8830592B2/example-2
- source: US8830592B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 29.1
- f_number: 4.41 to 5.88
- half_field_deg: 53.27 to 35.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging apparatus, and method for
manufacturing zoom lens". It has 14 elements and 3 aspheric surfaces. The focal length is 16.48 to
29.1 mm at f/4.41 to 5.88, with a half field of 53.27 to 35.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d24 |
|---|---|---|---|---|---|
| 1 | 16.48 | 4.41 | 53.27 | 22.83854 | 38.313134 |
| 2 | 24 | 5.29 | 41.72 | 7.47382 | 51.037431 |
| 3 | 29.1 | 5.88 | 35.932 | 1.5726 | 59.666937 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.0323 | 3 | 1.74443 / 49.53 | element 1, asphere |
| 2 | 14.8111 | 11 | air | asphere |
| 3 | 320.0965 | 3 | 1.5168 / 64.12 | element 2 |
| 4 | 70 | 1 | 1.55389 / 38.09 | element 3 |
| 5 | -993.8663 | 4.5 | air | asphere |
| 6 | -56.5907 | 2 | 1.816 / 46.63 | element 4 |
| 7 | 17.0196 | 7 | 1.60342 / 38.02 | element 5 |
| 8 | 73.8459 | 0.1 | air |  |
| 9 | 32.476 | 5 | 1.71736 / 29.52 | element 6 |
| 10 | -157.9244 | d10 | air |  |
| 11 | 23.8096 | 1 | 1.795 / 45.3 | element 7 |
| 12 | 15.6593 | 3 | 1.49782 / 82.56 | element 8 |
| 13 | -1090.622 | 6.00001 | air |  |
| 14 | infinity | 0.7 | air | stop |
| 15 | 26.398 | 2.5 | 1.49782 / 82.56 | element 9 |
| 16 | -79.3224 | 4.6 | air |  |
| 17 | -39.5467 | 8 | 1.744 / 44.79 | element 10 |
| 18 | -162.0229 | 2 | air |  |
| 19 | -92.3426 | 1 | 1.755 / 52.29 | element 11 |
| 20 | 20.8016 | 5 | 1.51823 / 58.89 | element 12 |
| 21 | -21.0542 | 0.1 | air |  |
| 22 | -344.4872 | 5.5 | 1.49782 / 82.56 | element 13 |
| 23 | -13.5094 | 1 | 1.83481 / 42.72 | element 14 |
| 24 | -31.7192 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 11.7063 | 2.52869E-07 | 5.513E-10 | 4.77913E-13 | -3.07832E-16 | -4.9549E-20 |
| 2 | -1.0947 | -6.70196E-06 | -1.78783E-08 | -5.15142E-12 | -4.83366E-14 | 2.1367E-16 |
| 5 | -1 | 2.5071E-05 | 2.09871E-08 | 1.63612E-10 | -1.20936E-13 | -1.7594E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.31 | mm | 0.153 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 53.27 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.04 | mm | 0.204 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.67 | mm | 0.239 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

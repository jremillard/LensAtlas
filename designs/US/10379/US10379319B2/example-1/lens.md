# Zoom lens, 17 elements, 16.48 to 33.95 mm, f/2.83

- lens: US10379319B2/example-1
- source: US10379319B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 2.83
- half_field_deg: 54 to 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing zoom lens". It has 17 elements and 7 aspheric surfaces. The focal length is 16.48 to
33.95 mm at f/2.83, with a half field of 54 to 31.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d17 | d22 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.83 | 54 | 28.899 | 2 | 7.082 | 4.315 | 18.070441 |
| 2 | 25.21 | 2.83 | 40 | 9.423 | 5.572 | 3.51 | 18.275 | 18.065775 |
| 3 | 33.95 | 2.83 | 31.8 | 0.5 | 7.582 | 1.5 | 32.723 | 18.063854 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.22991 | 2 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 19.62926 | 7.474 | air | asphere |
| 3 | 61.15202 | 2 | 1.90043 / 37.4 | element 2 |
| 4 | 26.50584 | 12.785 | air |  |
| 5 | -37.55896 | 2 | 1.49782 / 82.6 | element 3 |
| 6 | 312.9383 | 0.15 | air |  |
| 7 | 97.61558 | 6.381 | 2.001 / 29.1 | element 4 |
| 8 | -90.94529 | d8 | air |  |
| 9 | 45.42754 | 8.894 | 1.58313 / 59.4 | element 5, asphere |
| 10 | -33.86178 | 1.5 | 1.6516 / 58.6 | element 6 |
| 11 | -73.70296 | 1.496 | air |  |
| 12 | 108.06528 | 1.5 | 1.51742 / 52.2 | element 7 |
| 13 | 36.3259 | 6.862 | air |  |
| 14 | 27.56863 | 1.5 | 1.84416 / 24 | element 8 |
| 15 | 20.91099 | 12.393 | 1.48749 / 70.3 | element 9 |
| 16 | -40.66843 | 1.5 | 1.80328 / 25.5 | element 10 |
| 17 | -63.71042 | d17 | air |  |
| 18 | infinity | 3.5 | air |  |
| 19 | -208.4906 | 1.5 | 1.744 / 44.8 | element 11 |
| 20 | 26.99771 | 3.953 | 1.80244 / 25.6 | element 12 |
| 21 | 62.64116 | 1 | air | asphere |
| 22 | infinity | d22 | air |  |
| 23 | 26.91271 | 7.631 | 1.49782 / 82.6 | element 13 |
| 24 | -57.70103 | 1.5 | 1.88202 / 37.2 | element 14 |
| 25 | -93.99278 | 0.15 | air | asphere |
| 26 | 62.42449 | 1.5 | 1.90043 / 37.4 | element 15 |
| 27 | 19.07512 | 7.749 | 1.49782 / 82.6 | element 16 |
| 28 | 83.0593 | d28 | air |  |
| 29 | -135 | 5.076 | 1.7725 / 49.5 | element 17, asphere |
| 30 | -44.25074 | d30 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.9244 | -2.78471E-06 | 3.86364E-09 | -2.69774E-12 | 9.05111E-16 |
| 2 | -0.8225 | -2.58137E-06 | 2.51888E-09 | 2.34244E-12 | 1.66721E-16 |
| 9 | 0 | -2.9735E-06 | -1.01164E-09 | 5.03482E-12 | -6.96957E-15 |
| 21 | 0.278 | -2.19664E-07 | -2.34247E-08 | 1.80346E-10 | -4.74051E-13 |
| 25 | 0 | 1.15418E-05 | 5.82895E-09 | -4.75474E-12 | -1.24299E-13 |
| 29 | 0 | 1.07645E-05 | -4.55699E-08 | 1.3169E-10 | -1.37085E-13 |
| 30 | 0 | 1.60203E-05 | -5.49184E-08 | 1.40358E-10 | -1.3575E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.07 | mm | 0.0723 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 25.21 | mm | 0.101 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.065 | mm | 0.0723 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18.063 | mm | 0.0723 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 29: the patent prints A10 = 1.37085E-13. With the minus sign, which was lost and which the
  other examples have, the lens is as sharp over the field as they are; with the plus sign the edge
  of the image is blurred by several mm.

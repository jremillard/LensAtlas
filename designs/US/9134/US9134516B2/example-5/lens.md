# Zoom lens, 12 elements, 6.81 to 12.12 mm, f/4 to 5.82

- lens: US9134516B2/example-5
- source: US9134516B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.81 to 12.12
- f_number: 4 to 5.82
- half_field_deg: 50.88 to 33.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 12 elements and 3 aspheric surfaces. The focal length is 6.81 to
12.12 mm at f/4 to 5.82, with a half field of 50.88 to 33.09 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d21 |
|---|---|---|---|---|---|
| 1 | 6.81 | 4 | 50.875 | 17.61 | 13.935303 |
| 2 | 9.29 | 4.58 | 40.68 | 8.39 | 17.533157 |
| 3 | 12.12 | 5.82 | 33.09 | 2.5 | 21.62364 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.4963 | 1.6 | 1.693501 / 53.2 | element 1 |
| 2 | 8.7016 | 8.3378 | air | asphere |
| 3 | 1761.2505 | 1 | 1.77377 / 47.26 | element 2 |
| 4 | 16.2941 | 3.8243 | air | asphere |
| 5 | 320.1643 | 1 | 1.49782 / 82.51 | element 3 |
| 6 | 15.1875 | 2.5797 | 1.834 / 37.16 | element 4 |
| 7 | 65.6207 | 1.285 | air |  |
| 8 | 17.596 | 1.0216 | 1.75692 / 31.59 | element 5 |
| 9 | 22.0706 | d9 | air |  |
| 10 | 34.9822 | 3.0305 | 1.58144 / 40.95 | element 6 |
| 11 | -131.0907 | 4.21 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 10.5784 | 2 | 1.49782 / 82.56 | element 7 |
| 14 | -25.3658 | 0.8 | 1.744 / 44.82 | element 8 |
| 15 | 24.7717 | 1.795 | air |  |
| 16 | 15.4535 | 0.8 | 1.719995 / 50.23 | element 9 |
| 17 | 8.7427 | 6.6128 | 1.49782 / 82.56 | element 10 |
| 18 | -79.6252 | 1.5 | air |  |
| 19 | 31.6386 | 4 | 1.49782 / 82.56 | element 11 |
| 20 | -8.8693 | 1 | 1.77377 / 47.26 | element 12 |
| 21 | -31.4776 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.6202 | 1.7795E-04 | -8.50902E-07 | 8.80151E-09 | -4.92063E-11 |
| 4 | -9.6801 | 3.34768E-04 | -2.3145E-06 | 2.38667E-08 | -6.6272E-11 |
| 21 | -10.9668 | 5.14793E-05 | -1.99076E-07 | 1.90083E-08 | -3.13156E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.81 | mm | 0.0272 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.94 | mm | 0.0558 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 50.875 deg, position 1 | 7.95 | mm | 0.159 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 9.29 | mm | 0.0372 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.53 | mm | 0.0701 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 12.12 | mm | 0.0485 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 21.62 | mm | 0.0865 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

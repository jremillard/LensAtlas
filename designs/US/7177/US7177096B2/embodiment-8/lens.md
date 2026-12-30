# Zoom lens, 5 elements, 4.60 to 13.80 mm, f/3.5 to 6.7

- lens: US7177096B2/embodiment-8
- source: US7177096B2
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.60 to 13.80
- f_number: 3.5 to 6.7
- half_field_deg: 35.4 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 4.60 to 13.80 mm at f/3.5 to 6.7, with a half field of 35.4
to 11.9 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.60 | 3.5 | 35.4 | 8.37 | 5.1 | 1.350715 |
| 2 | 7.00 | 4.2 | 23.1 | 4.21 | 6.92 | 1.358643 |
| 3 | 13.80 | 6.7 | 11.9 | 0.29 | 12.08 | 1.366479 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.883 / 40.8 | element 1 |
| 2 | 3.952 | 1.15 | air |  |
| 3 | 9.514 | 0.87 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 219.244 | d4 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 3.595 | 0.99 | 1.834 / 45.2 | element 3, asphere |
| 7 | 125 | 1.24 | 1.83392 / 28.3 | element 4 |
| 8 | 2.946 | 1.6 | 1.58636 / 60.9 | element 5 |
| 9 | 17.684 | d9 | air | asphere |
| 10 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 0.00045858 | -0.00011575 | 4.328e-06 |
| 4 | 0 | -0.00061915 | -0.00012546 |  |
| 6 | 0 | -0.00020734 | -3.1329e-05 |  |
| 9 | 0 | 0.0087631 | 0.0016974 | 2.2e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.60 | mm | 0.0184 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 7.00 | mm | 0.028 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 13.80 | mm | 0.0552 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed back focal distance of 1.04 counts the light behind the last lens as if it ran in air
  only: with the cover plate the focus lies 0.31 farther back. The value is left out of the expected
  results.
- The patent gives the stop only in words, 0.2 in front of its surface 5. It is surface 5 here, so
  the later surfaces have a number that is higher by one than in the patent.

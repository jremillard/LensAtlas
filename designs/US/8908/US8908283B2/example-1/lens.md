# Zoom lens, 8 elements, 18.5 to 53.5 mm, f/3.5 to 5.8

- lens: US8908283B2/example-1
- source: US8908283B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.5
- f_number: 3.5 to 5.8
- half_field_deg: 38.5 to 14.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging apparatus, and method for
forming image by the optical system". It has 8 elements and one aspheric surface. The focal length
is 18.5 to 53.5 mm at f/3.5 to 5.8, with a half field of 38.5 to 14.95 degrees. The table gives 3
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 |
|---|---|---|---|---|---|
| 1 | 18.5 | 3.5 | 38.5 | 44.15 | 40.379463 |
| 2 | 35 | 4.5 | 22.25 | 13.67 | 60.252484 |
| 3 | 53.5 | 5.8 | 14.95 | 1.86 | 82.517185 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.7116 | 2 | 1.883 / 40.8 | element 1 |
| 2 | 17.58 | 0.2 | 1.55389 / 38.1 | element 2 |
| 3 | 12.6532 | 11.55 | air | asphere |
| 4 | 33.2422 | 2.8 | 2.14352 / 17.8 | element 3 |
| 5 | 51.5817 | d5 | air |  |
| 6 | 29.8617 | 2.5 | 1.49782 / 82.6 | element 4 |
| 7 | -64.433 | 2 | air |  |
| 8 | infinity | 1.8 | air | stop |
| 9 | 73.9122 | 4.1 | 1.6516 / 58.5 | element 5 |
| 10 | -15.5658 | 1 | 1.7725 / 49.6 | element 6 |
| 11 | 210.7172 | 11.2 | air |  |
| 12 | -522.2353 | 0.9 | 1.834 / 37.2 | element 7 |
| 13 | 16.9886 | 4.5 | 1.62041 / 60.3 | element 8 |
| 14 | -27.1583 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 3 | -0.9159 | -7.4262E-06 | 6.0257E-06 | -2.7752E-08 | 4.15E-11 | -1.5448E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.38 | mm | 0.162 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.25 | mm | 0.241 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 53.5 | mm | 0.214 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.53 | mm | 0.33 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

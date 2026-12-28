# Zoom lens, 7 elements, 14.35 to 40.95 mm, f/3.64 to 5.82

- lens: US9602733B2/example-10
- source: US9602733B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.35 to 40.95
- f_number: 3.64 to 5.82
- half_field_deg: 41.63 to 14.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 7 elements and 6 aspheric surfaces. The focal length
is 14.35 to 40.95 mm at f/3.64 to 5.82, with a half field of 41.63 to 14.87 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 14.35 | 3.64 | 41.63 | 19.73 | 3.01 | 3.97 |
| 2 | 24.24 | 4.45 | 24.135 | 7.05 | 8.53 | 5.51 |
| 3 | 40.95 | 5.82 | 14.865 | 0.6 | 13.8 | 14.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -168.268 | 0.8 | 1.854 / 40.39 | element 1, asphere |
| 2 | 15.084 | 3.5 | air | asphere |
| 3 | 21.978 | 1.5 | 1.94595 / 17.98 | element 2 |
| 4 | 37.039 | d4 | air |  |
| 5 | 8.851 | 2.27 | 1.76802 / 49.24 | element 3, asphere |
| 6 | 16.925 | 2 | air |  |
| 7 | infinity | 1.06 | air | stop |
| 8 | 25.356 | 3 | 1.7432 / 49.34 | element 4, asphere |
| 9 | -7.627 | 0.6 | 1.8 / 29.84 | element 5 |
| 10 | 89.056 | d10 | air |  |
| 11 | 199.095 | 0.4 | 1.58313 / 59.38 | element 6 |
| 12 | 18.947 | d12 | air | asphere |
| 13 | -115.357 | 3.3 | 1.76802 / 49.24 | element 7 |
| 14 | -22.102 | 12 | air | asphere |
| 15 | infinity | 3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.72241E-05 | -5.99429E-08 | 1.91612E-11 |
| 2 | 0 | 2.14057E-06 | 1.97234E-07 | -1.42016E-09 |
| 5 | 0 | 4.22435E-05 | 5.32305E-08 | 6.25519E-08 |
| 8 | 0 | -2.99726E-04 | -2.22853E-06 | -2.47487E-07 |
| 12 | 0 | 8.99368E-05 | -6.95079E-07 | 0 |
| 14 | 0 | -1.81614E-07 | -3.28774E-08 | 1.79232E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.35 | mm | 0.0574 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.63 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 24.24 | mm | 0.097 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 40.95 | mm | 0.164 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

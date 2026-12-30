# Zoom lens, 10 elements, 4.8 to 33.596 mm, f/3.21 to 5.98

- lens: US8472124B2/example-6
- source: US8472124B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 33.596
- f_number: 3.21 to 5.98
- half_field_deg: 42.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 9 aspheric surfaces. The focal length
is 4.8 to 33.596 mm at f/3.21 to 5.98, with a half field of 42.7 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.79972 | 3.2067 | 42.7 | 0.4 | 8.32803 | 2.60046 | 3.45059 |
| 2 | 12.5982 | 4.5219 | not given | 6.20872 | 3.73374 | 7.3899 | 3.31498 |
| 3 | 33.5956 | 5.98 | not given | 11.9032 | 0.7 | 13.6333 | 1.49666 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.7761 | 0.1 | 1.63387 / 23.38 | element 1, asphere |
| 2 | 9.2401 | 3.3169 | 1.62263 / 58.16 | element 2, asphere |
| 3 | 49.7298 | d3 | air | asphere |
| 4 | 49.4281 | 0.7 | 1.883 / 40.76 | element 3 |
| 5 | 3.9335 | 1.9 | air |  |
| 6 | -25.4911 | 1 | 1.63387 / 23.38 | element 4, asphere |
| 7 | -4.7845 | 0.8 | 1.62263 / 58.16 | element 5, asphere |
| 8 | -26.5242 | d8 | air | asphere |
| 9 | infinity | -0.3 | air | stop |
| 10 | 5.7804 | 1.8206 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -6.4315 | 0.1 | air | asphere |
| 12 | 8.0856 | 1.5967 | 1.6968 / 55.53 | element 7 |
| 13 | -9.5283 | 0.3 | 1.69895 / 30.13 | element 8 |
| 14 | 3.4589 | d14 | air |  |
| 15 | -15.2732 | 1.5 | 1.53071 / 55.69 | element 9 |
| 16 | -8.4318 | d16 | air |  |
| 17 | 17.7722 | 1.2 | 1.53071 / 55.69 | element 10, asphere |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5515 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.0207E-05 | 7.8263E-07 | -1.5101E-09 | 0 |
| 2 | 0 | -1.2751E-04 | 1.8248E-06 | -2.47E-08 | 0 |
| 3 | 0 | -9.5712E-05 | 2.7897E-06 | -2.933E-08 | 1.4761E-10 |
| 6 | 33.6183 | -8.8519E-04 | -1.5697E-05 | -7.0488E-06 | 1.0529E-07 |
| 7 | 0 | 6.1028E-04 | -1.4572E-04 | 0 | 0 |
| 8 | 0 | -1.8064E-03 | -1.7011E-05 | -2.3073E-06 | 0 |
| 10 | 0.0245 | -3.3011E-03 | -6.8213E-05 | -3.7016E-05 | -4.0001E-06 |
| 11 | -6.1187 | -3.6262E-03 | 8.0005E-05 | -5.3596E-05 | 0 |
| 17 | 0 | -9.2442E-04 | 1.2952E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.79972 | mm | 0.0192 | printed | lens table of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.7 deg, position 1 | 3.83 | mm | 0.0766 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 12.5982 | mm | 0.0504 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 33.5956 | mm | 0.134 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

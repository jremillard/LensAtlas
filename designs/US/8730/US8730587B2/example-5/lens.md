# Zoom lens, 13 elements, 4.005 to 46.259 mm, f/1.84 to 2.87

- lens: US8730587B2/example-5
- source: US8730587B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.005 to 46.259
- f_number: 1.84 to 2.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 6 aspheric surfaces. The focal length is 4.005 to 46.259 mm at f/1.84
to 2.87. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.00461 | 1.8421 | not given | 0.7 | 32.484 | 16.3072 | 2.7358 |
| 2 | 13.616 | 2.2132 | not given | 20.61039 | 12.60361 | 10.74364 | 8.26236 |
| 3 | 46.2592 | 2.8656 | not given | 31.584 | 1.6 | 5.52358 | 13.51942 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.812 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | 34.286 | 9 | 1.48749 / 70.23 | element 2 |
| 3 | 672.762 | 0.15 | air |  |
| 4 | 33.494 | 5.15 | 1.72916 / 54.68 | element 3 |
| 5 | 99.736 | d5 | air |  |
| 6 | 401.887 | 1.1 | 1.72916 / 54.68 | element 4 |
| 7 | 7.128 | 4.28 | air |  |
| 8 | 43 | 1.1 | 1.53368 / 55.9 | element 5, asphere |
| 9 | 17.6153 | 1.67 | air | asphere |
| 10 | -16.79 | 0.85 | 1.63854 / 55.45 | element 6 |
| 11 | 104.607 | 2.2 | 1.94595 / 17.98 | element 7 |
| 12 | -30.722 | d12 | air |  |
| 13 | infinity | 0.7 | air | stop |
| 14 | 13.2039 | 3.2 | 1.53368 / 55.9 | element 8, asphere |
| 15 | -19.6413 | 0.15 | air | asphere |
| 16 | 99.929 | 0.7 | 1.84666 / 23.78 | element 9 |
| 17 | 18.749 | d17 | air |  |
| 18 | 20.538 | 3.4 | 1.72342 / 37.95 | element 10 |
| 19 | -34.244 | 0.15 | air |  |
| 20 | 16.119 | 3.8 | 1.58313 / 59.38 | element 11 |
| 21 | -16.119 | 0.7 | 1.80518 / 25.42 | element 12 |
| 22 | 15.861 | d22 | air |  |
| 23 | -100 | 1.6 | 1.53368 / 55.9 | element 13, asphere |
| 24 | -13.9435 | 2.7 | air | asphere |
| 25 | infinity | 1 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.3 | air |  |
| 27 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.533 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -4.4787E-04 | 7.3678E-06 | -4.4682E-08 |
| 9 | 0 | -7.0011E-04 | 8.7587E-06 | -1.1554E-07 |
| 14 | 0 | -8.4732E-05 | 4.6644E-08 | 0 |
| 15 | 0 | 7.4993E-05 | 0 | 0 |
| 23 | 0 | -5.0232E-04 | 8.8113E-06 | 6.2288E-08 |
| 24 | 0 | -1.0619E-05 | 5.5555E-06 | 1.64E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.00461 | mm | 0.016 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53296 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 13.616 | mm | 0.0545 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53296 | mm | 0.00681 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 46.2592 | mm | 0.185 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53296 | mm | 0.0231 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

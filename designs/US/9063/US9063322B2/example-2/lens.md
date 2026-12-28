# Zoom lens, 12 elements, 5.582 to 55.824 mm, f/3.08 to 5.83

- lens: US9063322B2/example-2
- source: US9063322B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.582 to 55.824
- f_number: 3.08 to 5.83
- half_field_deg: 35.6 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and imaging apparatus". It has 12
elements and 4 aspheric surfaces. The focal length is 5.582 to 55.824 mm at f/3.08 to 5.83, with a
half field of 35.6 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.582 | 3.08 | 35.6 | 1 | 14.86 | 2.976 | 1 |
| 2 | 17.653 | 4.48 | 12.8 | 9.285 | 7.208 | 3.322 | 5.706 |
| 3 | 55.824 | 5.83 | 4.1 | 17.341 | 0.8 | 5.2 | 6.545 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.523984 | 1 | 2.00069 / 25.46 | element 1 |
| 2 | 33.050228 | 3.5 | 1.5924 / 68.4 | element 2 |
| 3 | -62.707217 | 0.1 | air |  |
| 4 | 20.27098 | 2.5 | 1.5924 / 68.4 | element 3 |
| 5 | 58.159046 | d5 | air |  |
| 6 | -82.092241 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 6.736333 | 2 | air |  |
| 8 | -26.721744 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 6.437753 | 2.2 | 1.84666 / 23.78 | element 6 |
| 10 | -48.074437 | d10 | air |  |
| 11 | 5.551186 | 2.2 | 1.5168 / 64.2 | element 7 |
| 12 | -11.59611 | 0.6 | 2.00069 / 25.46 | element 8 |
| 13 | -57.062529 | 0.2 | air |  |
| 14 | 13.18736 | 1 | 1.50957 / 56.36 | element 9, asphere |
| 15 | -16.278102 | 1.068 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 14.196261 | 1.6 | 1.50957 / 56.36 | element 10, asphere |
| 18 | -7.442067 | 0.4 | air | asphere |
| 19 | -3.619089 | 0.6 | 1.883 / 40.8 | element 11 |
| 20 | 5.397045 | 1.6 | 1.58144 / 40.89 | element 12 |
| 21 | -9.878848 | d21 | air |  |
| 22 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 23 | infinity | 2.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -2.6711E-03 | -8.0942E-05 | -9.8763E-06 | 2.4835E-08 |
| 15 | 0 | -2.0109E-03 | -5.3296E-05 | -6.1076E-06 | -1.4527E-08 |
| 17 | 0 | -1.8826E-03 | -4.0225E-04 | 1.6106E-04 | -2.369E-05 |
| 18 | 0 | -4.6163E-03 | -6.7027E-04 | 2.5131E-04 | -4.0598E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.582 | mm | 0.0223 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 17.653 | mm | 0.0706 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 55.824 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

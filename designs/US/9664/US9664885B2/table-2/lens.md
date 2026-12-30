# Zoom lens, 17 elements, 56.58 to 195 mm, f/4.5 to 6.45

- lens: US9664885B2/table-2
- source: US9664885B2
- example: TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.58 to 195
- f_number: 4.5 to 6.45
- half_field_deg: 13.57 to 4.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including zoom lens". It has 17 elements and 2 aspheric surfaces. The focal length is 56.58 to 195
mm at f/4.5 to 6.45, with a half field of 13.57 to 4.01 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 56.58 | 4.5 | 13.57 | 1.53 | 20.58 | 2 | 15 |
| 2 | 135.17 | 6.15 | 5.77 | 23.89 | 5.87 | 4.38 | 27.33 |
| 3 | 195 | 6.45 | 4.01 | 33.88 | 0.8 | 2.1 | 34.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.119 | 3 | 1.48749 / 70.2 | element 1 |
| 2 | 201.498 | 0.2 | air |  |
| 3 | 71.951 | 1.5 | 1.80610 / 40.9 | element 2 |
| 4 | 31.860 | 5.2 | 1.48749 / 70.2 | element 3 |
| 5 | -285.518 | d5 | air |  |
| 6 | -92.574 | 0.9 | 1.72000 / 50.2 | element 4 |
| 7 | 18.111 | 2.7 | 1.84666 / 23.9 | element 5 |
| 8 | 46.952 | 1.8 | air |  |
| 9 | -45.312 | 0.9 | 1.77250 / 49.6 | element 6 |
| 10 | 210.852 | d10 | air |  |
| 11 | 21.200 | 3.6 | 1.66672 / 48.3 | element 7 |
| 12 | -322.417 | 1.9 | air |  |
| 13 | 16.414 | 5 | 1.49700 / 81.5 | element 8 |
| 14 | -83.325 | 0.9 | 1.84666 / 23.9 | element 9 |
| 15 | 28.101 | 2.9 | air |  |
| 16 | infinity | 3.1 | air | stop |
| 17 | 107.117 | 2.2 | 1.58313 / 59.4 | element 10, asphere |
| 18 | 5000.000 | 3.5 | air | asphere |
| 19 | -62.876 | 1.5 | 1.80610 / 33.3 | element 11 |
| 20 | -17.814 | 0.6 | 1.69350 / 53.2 | element 12 |
| 21 | 25.410 | 3.02 | air |  |
| 22 | 18.605 | 2.8 | 1.48749 / 70.2 | element 13 |
| 23 | -29.243 | d23 | air |  |
| 24 | 783.879 | 0.6 | 1.69680 / 55.5 | element 14 |
| 25 | 11.627 | 2 | 1.54072 / 47.2 | element 15 |
| 26 | 33.610 | 13.36 | air |  |
| 27 | -36.199 | 3.3 | 1.76200 / 40.1 | element 16 |
| 28 | -14.492 | 1 | 1.51633 / 64.1 | element 17 |
| 29 | -221.311 | d29 | air |  |
| 30 | infinity | 1.5 | 1.54400 / 60.0 | prism, filter or cover glass |
| 31 | infinity | 1.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 0 | -2.5357E-05 | 4.03139E-07 | 1.22767E-08 | -1.35636E-10 | 4.4245E-13 |
| 18 | 0 | 8.91706E-05 | 8.5329E-07 | 1.09231E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.58 | mm | 0.226 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.78 | mm | 0.0283 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.57 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 135.17 | mm | 0.541 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.78 | mm | 0.0676 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.77 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.78 | mm | 0.0975 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.

# Zoom lens, 17 elements, 56.5 to 194.01 mm, f/3.78 to 6.5

- lens: US10025075B2/lens-table-1
- source: US10025075B2
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.5 to 194.01
- f_number: 3.78 to 6.5
- half_field_deg: 13.59 to 4.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 2 aspheric surfaces. The focal length is 56.5 to 194.01
mm at f/3.78 to 6.5, with a half field of 13.59 to 4.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 56.5 | 3.78 | 13.59 | 3.86 | 15.12 | 4.09 | 10.025977 |
| 2 | 125.64 | 5.24 | 6.21 | 23.48 | 3.64 | 5.48 | 23.737952 |
| 3 | 194.01 | 6.5 | 4.03 | 32.68 | 1.27 | 1.5 | 44.188517 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.382 | 3.1 | 1.48749 / 70.2 | element 1 |
| 2 | 184.452 | 0.2 | air |  |
| 3 | 87.017 | 1.5 | 1.72047 / 34.7 | element 2 |
| 4 | 43.783 | 5.3 | 1.48749 / 70.2 | element 3 |
| 5 | -207.658 | d5 | air |  |
| 6 | -92.7 | 0.9 | 1.6935 / 50.8 | element 4 |
| 7 | 20.215 | 2.8 | 1.80809 / 22.8 | element 5 |
| 8 | 51.908 | 1.99 | air |  |
| 9 | -41.117 | 0.9 | 1.804 / 46.6 | element 6 |
| 10 | 1367.687 | d10 | air |  |
| 11 | 20.229 | 4.37 | 1.57099 / 50.8 | element 7 |
| 12 | -222.747 | 0.5 | air |  |
| 13 | 16.872 | 4.52 | 1.497 / 81.5 | element 8 |
| 14 | -306.488 | 0.9 | 1.84666 / 23.8 | element 9 |
| 15 | 27.205 | 2.81 | air |  |
| 16 | infinity | 2.53 | air | stop |
| 17 | 54.427 | 2 | 1.58313 / 59.4 | element 10, asphere |
| 18 | 160.134 | 1.5 | air | asphere |
| 19 | -138.752 | 1.82 | 1.8061 / 33.3 | element 11 |
| 20 | -25.017 | 0.8 | 1.6968 / 55.5 | element 12 |
| 21 | 30.284 | 1.82 | air |  |
| 22 | 19.262 | 4.16 | 1.48749 / 70.2 | element 13 |
| 23 | -45.399 | d23 | air |  |
| 24 | 186.197 | 0.6 | 1.6968 / 55.5 | element 14 |
| 25 | 13.287 | 2 | 1.54072 / 47.2 | element 15 |
| 26 | 39.121 | 19.1 | air |  |
| 27 | -32.141 | 3.3 | 1.8061 / 33.3 | element 16 |
| 28 | -18.391 | 1 | 1.48749 / 70.2 | element 17 |
| 29 | 279.85 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -3.16609E-05 | 3.39904E-07 | 4.7386E-09 | -4.98257E-11 |
| 18 | 0 | 5.67745E-05 | 6.21973E-07 | 6.27275E-09 | -4.26978E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.5 | mm | 0.226 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 125.64 | mm | 0.503 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 194.01 | mm | 0.776 | printed | lens table of Lens table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.0 | mm | 0.04 | printed | lens table of Lens table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.73 | mm | 0.0949 | printed | lens table of Lens table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.13 | mm | 0.177 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

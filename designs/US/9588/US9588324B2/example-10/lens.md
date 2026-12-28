# Zoom lens, 12 elements, 12.4 to 35.71 mm, f/1.8 to 2.42

- lens: US9588324B2/example-10
- source: US9588324B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 35.71
- f_number: 1.8 to 2.42
- half_field_deg: 45.88 to 16.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 8 aspheric surfaces. The focal length is 12.4 to 35.71 mm at f/1.8 to
2.42, with a half field of 45.88 to 16.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 1.8 | 45.885 | 0.5 | 4.09 | 8.58 | 6.18 | 0.5 |
| 2 | 21.04 | 2.2 | 27.58 | 8.82 | 3.9 | 4.32 | 3.84 | 7.72 |
| 3 | 35.71 | 2.42 | 16.86 | 12.44 | 3.5 | 0.85 | 1.04 | 20.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.843 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 27.649 | 6.73 | 1.72916 / 54.68 | element 2 |
| 3 | 224.046 | d3 | air |  |
| 4 | 102.187 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 11.666 | 5.31 | air | asphere |
| 6 | 557.012 | 0.7 | 1.85135 / 40.1 | element 4 |
| 7 | 19.42 | 2.94 | 1.94595 / 17.98 | element 5 |
| 8 | -479.574 | d8 | air |  |
| 9 | -16 | 0.7 | 1.85135 / 40.1 | element 6, asphere |
| 10 | -32.293 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 19.204 | 6.9 | 1.7432 / 49.34 | element 7, asphere |
| 13 | -35.869 | 1.61 | air | asphere |
| 14 | 29.056 | 6.22 | 1.61772 / 49.81 | element 8 |
| 15 | -15.477 | 0.7 | 1.92286 / 20.88 | element 9 |
| 16 | 64.476 | 3.2 | air |  |
| 17 | 124.43 | 4.11 | 1.53071 / 55.69 | element 10, asphere |
| 18 | -18.09 | d18 | air | asphere |
| 19 | -46.065 | 3.5 | 1.92286 / 20.88 | element 11 |
| 20 | -20.92 | 2.98 | air |  |
| 21 | -17.617 | 0.8 | 1.85135 / 40.1 | element 12 |
| 22 | 2147.238 | d22 | air | asphere |
| 23 | infinity | 4 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 6.55986E-06 | -8.11138E-09 | -4.75807E-11 |
| 5 | 0 | -5.19027E-06 | 4.10342E-08 | 0 |
| 9 | 0 | 1.81775E-05 | 8.44383E-08 | 0 |
| 12 | 0 | -1.23181E-05 | 3.2005E-08 | -9.59551E-12 |
| 13 | 0 | 3.06649E-05 | -3.23801E-08 | 0 |
| 17 | 0 | -1.31977E-05 | -9.89665E-08 | 0 |
| 18 | 0 | 1.01527E-04 | -8.28177E-08 | 2.6768E-09 |
| 22 | 0 | -3.40514E-05 | 8.3522E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.885 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 21.04 | mm | 0.0842 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 35.71 | mm | 0.143 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

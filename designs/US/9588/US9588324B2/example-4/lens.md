# Zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42

- lens: US9588324B2/example-4
- source: US9588324B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 35.71
- f_number: 1.8 to 2.42
- half_field_deg: 45.89 to 16.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 9 aspheric surfaces. The focal length is 12.4 to 35.71 mm at f/1.8 to
2.42, with a half field of 45.89 to 16.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 1.8 | 45.89 | 0.5 | 3.5 | 8.78 | 3.16 | 0.5 |
| 2 | 21.04 | 2.2 | 27.26 | 9.37 | 4.04 | 4.08 | 2.09 | 6.46 |
| 3 | 35.71 | 2.42 | 16.805 | 13.48 | 3.5 | 0.85 | 0.5 | 17.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.021 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 28.24 | 6.82 | 1.72916 / 54.68 | element 2 |
| 3 | 420.457 | d3 | air |  |
| 4 | 105.858 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 12.174 | 5.17 | air | asphere |
| 6 | -229.834 | 0.7 | 1.85135 / 40.1 | element 4 |
| 7 | 19.226 | 3.21 | 1.94595 / 17.98 | element 5 |
| 8 | -110.413 | d8 | air |  |
| 9 | -16 | 0.7 | 1.85135 / 40.1 | element 6, asphere |
| 10 | -32.294 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 18.179 | 6.7 | 1.7432 / 49.34 | element 7, asphere |
| 13 | -28.413 | 3.2 | air | asphere |
| 14 | 57.975 | 0.7 | 1.92286 / 20.88 | element 8 |
| 15 | 11.506 | 3.9 | 1.58313 / 59.38 | element 9 |
| 16 | 22.947 | 0.68 | air |  |
| 17 | 19.599 | 7 | 1.53071 / 55.69 | element 10, asphere |
| 18 | -16.419 | d18 | air | asphere |
| 19 | -54.476 | 2.24 | 1.92286 / 20.88 | element 11 |
| 20 | -27.007 | 0.5 | air |  |
| 21 | -54.849 | 2 | 1.53071 / 55.69 | element 12, asphere |
| 22 | 106.919 | 4.81 | air |  |
| 23 | -12.578 | 0.8 | 1.85135 / 40.1 | element 13 |
| 24 | -31.258 | d24 | air | asphere |
| 25 | infinity | 4 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 2.65935E-06 | 2.58636E-08 | -1.43797E-10 |
| 5 | 0 | -7.67951E-06 | 6.98003E-08 | 0 |
| 9 | 0 | 1.61068E-05 | 3.21198E-09 | 0 |
| 12 | 0 | -3.61258E-05 | 9.64754E-08 | -3.6071E-10 |
| 13 | 0 | 5.10546E-05 | -4.63312E-08 | 0 |
| 17 | 0 | -5.187E-07 | 3.60189E-08 | 9.28612E-11 |
| 18 | 0 | 8.85449E-05 | 1.14899E-07 | 2.05052E-10 |
| 21 | 0 | 7.76872E-05 | 3.15103E-07 | 0 |
| 24 | 0 | 3.1775E-06 | 1.87972E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.89 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 21.04 | mm | 0.0842 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 35.71 | mm | 0.143 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

# Zoom lens, 7 elements, 7.959 to 23.85 mm, f/3.19 to 4.35

- lens: US7006302B2/example-14
- source: US7006302B2
- example: Example 14, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.959 to 23.85
- f_number: 3.19 to 4.35
- half_field_deg: 30 to 10.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image-formation lens,system and imaging system
using the same". It has 7 elements and 4 aspheric surfaces. The focal length is 7.959 to 23.85 mm at
f/3.19 to 4.35, with a half field of 30 to 10.63 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 7.959 | 3.19 | 30 | 19.64 | 1.43 | 5.56 |
| 2 | 15.018 | 3.55 | 16.64 | 7.54 | 9.56 | 4 |
| 3 | 23.85 | 4.35 | 10.63 | 2.2 | 17.93 | 2.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.606 | 1.2 | 1.60762 / 63.76 | element 1 |
| 2 | 7.9 | 3.34 | air |  |
| 3 | 30.296 | 2.4 | 1.58423 / 30.49 | element 2, asphere |
| 4 | 273.072 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 9.472 | 2 | 1.75881 / 50.65 | element 3, asphere |
| 7 | 300.944 | 0.1 | air | asphere |
| 8 | 14.801 | 2.4 | 1.788 / 47.4 | element 4 |
| 9 | -22.681 | 2.88 | 1.7114 / 28.95 | element 5 |
| 10 | 4.827 | 1.3 | air |  |
| 11 | 10.058 | 1.5 | 1.729 / 54.8 | element 6 |
| 12 | 18.866 | d12 | air |  |
| 13 | -114.527 | 2 | 1.74637 / 52.26 | element 7 |
| 14 | -18.783 | d14 | air |  |
| 15 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -13.972 | -7.21162E-05 | -4.84391E-06 | 1.75836E-07 | 1.94666E-09 |
| 4 | 1884.188 | -2.7529E-04 | -7.9031E-06 | 3.09273E-07 | -5.54978E-11 |
| 6 | 0.014 | 1.17229E-04 | -9.88926E-06 | 0 | 0 |
| 7 | 0 | 3.03311E-04 | -1.40106E-05 | 8.25907E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.959 | mm | 0.0318 | printed | TABLE-US-00015 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.0 deg, position 1 | 4.44 | mm | 0.0888 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 15.018 | mm | 0.0601 | printed | TABLE-US-00015 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.64 deg, position 2 | 4.44 | mm | 0.0888 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 23.85 | mm | 0.0954 | printed | TABLE-US-00015 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.63 deg, position 3 | 4.44 | mm | 0.0888 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

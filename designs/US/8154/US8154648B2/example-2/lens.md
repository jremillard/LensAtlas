# Zoom lens, 8 elements, 4.95 to 23.33 mm, f/2.87 to 6.02

- lens: US8154648B2/example-2
- source: US8154648B2
- example: Example 2, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.95 to 23.33
- f_number: 2.87 to 6.02
- half_field_deg: 42.15 to 8.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 7 aspheric surfaces. The focal length is 4.95 to 23.33 mm at
f/2.87 to 6.02, with a half field of 42.15 to 8.99 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.95 | 2.87 | 42.145 | 15.65 | 2.84 | 2.8 |
| 2 | 11.19 | 4.71 | 18.7 | 5.19 | 9.8 | 1.85 |
| 3 | 23.33 | 6.02 | 8.995 | 0.2 | 21.06 | 2.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.322 | 0.85 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 7.203 | 1.71 | air | asphere |
| 3 | 11.177 | 1.68 | 2.00178 / 19.3 | element 2 |
| 4 | 25.65 | d4 | air |  |
| 5 | 5.019 | 1.85 | 1.58313 / 59.38 | element 3, asphere |
| 6 | 26.956 | 0.1 | air | asphere |
| 7 | 8.399 | 1.52 | 1.883 / 40.76 | element 4 |
| 8 | 32.055 | 0.6 | 1.84666 / 23.78 | element 5 |
| 9 | 4.17 | 0.6 | air |  |
| 10 | 9.972 | 1.13 | 1.65412 / 39.68 | element 6 |
| 11 | -63.359 | 0.3 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -15.933 | 1.89 | 1.55332 / 71.68 | element 7, asphere |
| 14 | -6.47 | d14 | air | asphere |
| 15 | -7.637 | 0.85 | 1.5254 / 56.25 | element 8, asphere |
| 16 | -15.47 | 0.3 | air |  |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.99109E-04 | -8.94706E-06 | 1.00727E-07 | -7.91343E-10 |
| 2 | 0 | 2.6107E-04 | -5.93572E-06 | 7.91557E-08 | -6.87609E-09 |
| 5 | 0 | -2.51325E-05 | -7.06371E-06 | 7.37768E-06 | 0 |
| 6 | 0 | 9.96217E-04 | 2.63226E-06 | 1.36408E-05 | -4.27886E-10 |
| 13 | 0 | -5.04802E-04 | -1.76423E-04 | 1.60553E-05 | -2.50741E-07 |
| 14 | 0 | 5.55538E-04 | -1.72511E-04 | 1.01417E-05 | 4.95291E-09 |
| 15 | 0 | 1.83506E-03 | -2.90323E-04 | 1.26326E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.95 | mm | 0.0198 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.7 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.145 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11.19 | mm | 0.0448 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.7 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.33 | mm | 0.0933 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 1.6321): one fb (1.70) printed for all positions; the table
  gives 1.632 at this one.

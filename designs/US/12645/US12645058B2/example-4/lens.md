# Zoom lens, 11 elements, 51.47 to 210.87 mm, f/5.1 to 7.24

- lens: US12645058B2/example-4
- source: US12645058B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.47 to 210.87
- f_number: 5.1 to 7.24
- half_field_deg: 14.86 to 3.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus and
image pickup system having the same". It has 11 elements and one aspheric surface. The focal length
is 51.47 to 210.87 mm at f/5.1 to 7.24, with a half field of 14.86 to 3.71 degrees. The table gives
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

| position | focal length | F-number | half field (deg) | d3 | d6 | d11 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 51.47 | 5.1 | 14.86 | 2 | 20.6 | 9.66 | 16.75 | 9.65 | 15.54 |
| 2 | 114.27 | 6.43 | 6.82 | 38.81 | 13.52 | 3.63 | 9.01 | 31.86 | 14.18 |
| 3 | 210.87 | 7.24 | 3.71 | 59.86 | 4.06 | 1 | 2.11 | 44.34 | 20.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.458 | 1.5 | 1.91082 / 35.2 | element 1 |
| 2 | 35.037 | 5.15 | 1.497 / 81.5 | element 2 |
| 3 | -366.33 | d3 | air |  |
| 4 | -56.903 | 0.8 | 1.7725 / 49.6 | element 3 |
| 5 | 16.111 | 2.23 | 2.0509 / 26.9 | element 4 |
| 6 | 31.017 | d6 | air |  |
| 7 | infinity | 0.38 | air | stop |
| 8 | 23.604 | 3.3 | 1.48749 / 70.2 | element 5 |
| 9 | -38.962 | 3.39 | air |  |
| 10 | -19.447 | 1 | 1.84666 / 23.9 | element 6 |
| 11 | -33.056 | d11 | air |  |
| 12 | 58.134 | 3.39 | 1.497 / 81.5 | element 7 |
| 13 | -19.972 | 1.08 | air |  |
| 14 | -24.146 | 1.9 | 1.5311 / 55.9 | element 8 |
| 15 | -36.705 | d15 | air | asphere |
| 16 | -173.201 | 1.5 | 1.89286 / 20.4 | element 9 |
| 17 | -42.875 | 0.7 | 1.7725 / 49.6 | element 10 |
| 18 | 34.214 | d18 | air |  |
| 19 | -20.708 | 2 | 1.67118 / 59.7 | element 11 |
| 20 | -23.875 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 0 | 2.95366E-05 | 1.01448E-07 | -4.38121E-09 | 1.20732E-10 | -1.07166E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.47 | mm | 0.206 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.54 | mm | 0.0622 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.86 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 114.27 | mm | 0.457 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.18 | mm | 0.0571 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.82 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 210.87 | mm | 0.843 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 20.68 | mm | 0.105 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.71 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 14.0778), `ih_3` (calculated 14.0867): the printed height
  is that without distortion.

# Zoom lens, 6 elements, 6.45 to 18.38 mm, f/3.29 to 5.6

- lens: US8208205B2/embodiment-4
- source: US8208205B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 18.38
- f_number: 3.29 to 5.6
- half_field_deg: 31 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 6 elements and 4 aspheric surfaces. The focal length is 6.45 to 18.38 mm at f/3.29
to 5.6, with a half field of 31 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.45 | 3.29 | 31 | 13.19 | 8.58 | 0.525392 |
| 2 | 12.42 | 4.44 | 17.33 | 3.57 | 12.71 | 0.541154 |
| 3 | 18.38 | 5.6 | 11.9 | 0.2 | 16.84 | 0.553244 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -75.457 | 0.6 | 1.919 / 35.8 | element 1 |
| 2 | 7.149 | 0.1 | 1.52421 / 51.4 | element 2 |
| 3 | 6.602 | 1.35 | air | asphere |
| 4 | 10.028 | 1.3 | 2.0196 / 21.5 | element 3 |
| 5 | 25.787 | d5 | air |  |
| 6 | 4.812 | 1.9 | 1.80139 / 45.5 | element 4, stop, asphere |
| 7 | -18.302 | 0.06 | air | asphere |
| 8 | -189.394 | 0.9 | 1.84666 / 23.8 | element 5 |
| 9 | 5.368 | 0.89 | air | asphere |
| 10 | -6.906 | 0.7 | 1.59201 / 67 | element 6 |
| 11 | -4.982 | d11 | air |  |
| 12 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.651078 | 5.99883E-06 | 9.87589E-07 | -9.60329E-08 | 1.02367E-09 |
| 6 | -0.0085286 | 1.93556E-04 | 4.40058E-05 | 5.23607E-08 | 2.92166E-07 |
| 7 | 0 | 2.0506E-03 | 0 | 0 | 0 |
| 9 | -0.622161 | 1.38996E-03 | 1.75786E-04 | -7.84165E-06 | 4.4618E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.0 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.42 | mm | 0.0497 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.33 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18.38 | mm | 0.0735 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.9 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful value** `ih_1` (calculated 3.4251): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 0.553244): one BF (0.50) printed for all positions; the
  paraxial focus of the table is 0.553.

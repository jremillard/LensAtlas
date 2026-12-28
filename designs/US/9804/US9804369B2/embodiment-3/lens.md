# Zoom lens, 12 elements, 4.76 to 132.9 mm, f/1.65 to 4

- lens: US9804369B2/embodiment-3
- source: US9804369B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.76 to 132.9
- f_number: 1.65 to 4
- half_field_deg: 34.33 to 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.76 to 132.9 mm at f/1.65 to
4, with a half field of 34.33 to 1.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.76 | 1.65 | 34.33 | 0.6 | 30.54 | 11.81 | 8.19 |
| 2 | 43.3 | 3.58 | 4.29 | 24.71 | 6.44 | 3.93 | 16.07 |
| 3 | 132.9 | 4 | 1.4 | 30 | 1.15 | 17.95 | 2.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.034 | 1.25 | 1.85478 / 24.8 | element 1 |
| 2 | 36.361 | 5.83 | 1.497 / 81.5 | element 2 |
| 3 | 302.8 | 0.15 | air |  |
| 4 | 38.769 | 3.75 | 1.59522 / 67.7 | element 3 |
| 5 | 120.928 | 0.1 | air |  |
| 6 | 32.197 | 2.96 | 1.59522 / 67.7 | element 4 |
| 7 | 72.003 | d7 | air |  |
| 8 | 59.45 | 0.5 | 1.95375 / 32.3 | element 5 |
| 9 | 6.419 | 2.12 | air |  |
| 10 | 26.411 | 0.45 | 1.91082 / 35.3 | element 6 |
| 11 | 13.903 | 1.81 | air |  |
| 12 | -14.972 | 0.45 | 1.91082 / 35.3 | element 7 |
| 13 | 74.173 | 0.15 | air |  |
| 14 | 20.961 | 1.87 | 1.95906 / 17.5 | element 8 |
| 15 | -28.794 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 11.204 | 4.81 | 1.58313 / 59.5 | element 9, asphere |
| 18 | -25.488 | 1.6 | air | asphere |
| 19 | 22.684 | 0.5 | 2.00069 / 25.5 | element 10 |
| 20 | 10.786 | d20 | air |  |
| 21 | 19.694 | 3.84 | 1.60311 / 60.6 | element 11 |
| 22 | -10.624 | 0.5 | 2.00069 / 25.5 | element 12 |
| 23 | -17.536 | d23 | air |  |
| 24 | infinity | 1.5 | 1.515 / 70 |  |
| 25 | infinity | 3.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 |
|---|---|---|---|---|
| 17 | -1.09931 | 7.88892E-07 | 2.87708E-06 | 2.26419E-09 |
| 18 | -11.5637 | -1.233E-05 | 3.64844E-06 | -1.41845E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.98 | mm | 0.0519 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.33 deg, position 1 | 3.25 | mm | 0.065 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 43.3 | mm | 0.173 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 20.86 | mm | 0.0834 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.29 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 132.9 | mm | 0.532 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.84 | mm | 0.0665 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.4 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.08429): the printed height is that without distortion.

# Zoom lens, 9 elements, 4.95 to 28.61 mm, f/2.87 to 4.6

- lens: US8351130B2/embodiment-6
- source: US8351130B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.95 to 28.61
- f_number: 2.87 to 4.6
- half_field_deg: 34.56 to 7.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 4 aspheric surfaces. The focal length is 4.95 to 28.61 mm at
f/2.87 to 4.6, with a half field of 34.56 to 7.71 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d11 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.95 | 2.87 | 34.56 | 0.7 | 33.51 | 12.02 | 4.22 | 12.33 |
| 2 | 13.48 | 4.51 | 16.04 | 8.84 | 17.15 | 1.69 | 8.49 | 19.14 |
| 3 | 100 | 5.73 | 2.22 | 41.68 | 2.17 | 2.69 | 27.83 | 16.43 |
| 4 | 6.42 | 3.32 | 31.1 | 1.52 | 28.64 | 7.3 | 6.14 | 13.18 |
| 5 | 28.61 | 4.6 | 7.71 | 23.19 | 6.4 | 5.19 | 11.75 | 24.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.574 | 1.1 | 1.8061 / 33.3 | element 1 |
| 2 | 40.349 | 0.2 | air |  |
| 3 | 26.709 | 5.5 | 1.497 / 81.5 | element 2, asphere |
| 4 | -84.904 | d4 | air | asphere |
| 5 | 108.417 | 1 | 1.883 / 40.8 | element 3 |
| 6 | 8.202 | 4 | air |  |
| 7 | -36.778 | 0.7 | 1.883 / 40.8 | element 4 |
| 8 | 39.577 | 0.2 | air |  |
| 9 | 16.659 | 2 | 1.94595 / 18 | element 5 |
| 10 | 88.16 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 9.278 | 3 | 1.58313 / 59.4 | element 6, asphere |
| 13 | -287.912 | 1.7 | air | asphere |
| 14 | 20.285 | 0.7 | 1.84666 / 23.9 | element 7 |
| 15 | 9.101 | 1 | air |  |
| 16 | -1903.336 | 2 | 1.48749 / 70.2 | element 8 |
| 17 | -19.642 | 0.3 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 20.56 | 2 | 1.48749 / 70.2 | element 9 |
| 20 | 154.16 | d20 | air |  |
| 21 | infinity | 1 | 1.51633 / 64.1 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.301923 | -1.71502E-06 | 4.11023E-09 | 1.59127E-11 |
| 4 | -10.2007 | 8.4245E-09 | 9.20998E-09 | 3.98408E-13 |
| 12 | -1.34167 | 9.53786E-05 | -2.44674E-08 | 4.22721E-09 |
| 13 | 1036.31 | 3.34184E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.95 | mm | 0.0198 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 13.98 | mm | 0.0559 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.56 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 13.48 | mm | 0.0539 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 20.8 | mm | 0.0832 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.04 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 18.09 | mm | 0.0724 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.22 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_4 | focal length | position 4 | 6.42 | mm | 0.0257 | printed | TABLE-US-00006 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 14.83 | mm | 0.0593 | printed | TABLE-US-00006 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 31.1 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_5 | focal length | position 5 | 28.61 | mm | 0.114 | printed | TABLE-US-00006 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 25.86 | mm | 0.103 | printed | TABLE-US-00006 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 7.71 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.03961), `ih_4` (calculated 3.55523): the printed height
  is that without distortion.

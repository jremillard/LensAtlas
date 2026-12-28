# Zoom lens, 12 elements, 5.07 to 68.6 mm, f/3.37 to 6.09

- lens: US8314996B2/embodiment-4
- source: US8314996B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 68.6
- f_number: 3.37 to 6.09
- half_field_deg: 33.33 to 3.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 5.07 to 68.6 mm
at f/3.37 to 6.09, with a half field of 33.33 to 3.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.37 | 33.33 | 1.2 | 16.27 | 1.9 | 4.34 | 4.3 |
| 2 | 14.88 | 4.32 | 14.6 | 10.84 | 5.1 | 1.12 | 6.46 | 11.46 |
| 3 | 68.6 | 6.09 | 3.23 | 25.8 | 0.28 | 3.26 | 19.6 | 6.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.829 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 28.443 | 2.8 | 1.456 / 90.3 | element 2 |
| 3 | -111.369 | 0.2 | air |  |
| 4 | 28.907 | 1.6 | 1.60311 / 60.6 | element 3 |
| 5 | 74.324 | d5 | air |  |
| 6 | -62.226 | 1.03 | 1.85135 / 40.1 | element 4 |
| 7 | 6.063 | 2.28 | air | asphere |
| 8 | -23.222 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 28.259 | 0.2 | air |  |
| 10 | 12.482 | 1.4 | 2.14352 / 17.8 | element 6 |
| 11 | 41.723 | d11 | air |  |
| 12 | 7.73 | 1.4 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -44.307 | 0.92 | air | asphere |
| 14 | infinity | 1.48 | air | stop |
| 15 | 14.928 | 0.6 | 1.94595 / 18 | element 8 |
| 16 | 7.828 | 0.51 | air |  |
| 17 | 44.931 | 1.45 | 1.60311 / 60.6 | element 9 |
| 18 | -10.044 | d18 | air |  |
| 19 | -20.84 | 0.5 | 1.48749 / 70.2 | element 10 |
| 20 | 39.734 | d20 | air |  |
| 21 | 15.54 | 2 | 1.6968 / 55.5 | element 11 |
| 22 | -31.36 | 0.6 | 1.72825 / 28.5 | element 12 |
| 23 | -2306.962 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.876488 | 4.28897E-04 | 1.21461E-05 | -2.23456E-07 | 7.87605E-09 |
| 12 | -1.3968 | 2.0632E-04 | 1.68052E-05 | 1.9834E-06 | -1.05023E-07 |
| 13 | -122.659 | 1.7254E-04 | 2.21046E-05 | 2.00595E-06 | -9.89895E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.73 | mm | 0.0229 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.33 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 14.88 | mm | 0.0595 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.88 | mm | 0.0515 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.6 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 68.6 | mm | 0.274 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.79 | mm | 0.0343 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.23 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.93503): the printed height is that without distortion.

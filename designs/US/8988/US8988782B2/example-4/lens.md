# Zoom lens, 8 elements, 3.69 to 20.85 mm, f/2.88 to 6.08

- lens: US8988782B2/example-4
- source: US8988782B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.69 to 20.85
- f_number: 2.88 to 6.08
- half_field_deg: 41.81 to 10.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 3.69 to 20.85 mm
at f/2.88 to 6.08, with a half field of 41.81 to 10.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.69 | 2.88 | 41.81 | 16.64 | 0.87 | 1.89 | 4.22 |
| 2 | 12.04 | 4.48 | 17.84 | 2.37 | 8.92 | 3.22 | 4.45 |
| 3 | 20.85 | 6.08 | 10.53 | 0.6 | 10.26 | 12.85 | 3.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1153.289 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.688 | 2.44 | air | asphere |
| 3 | 10.163 | 1.4 | 2.14352 / 17.8 | element 2 |
| 4 | 18.231 | d4 | air |  |
| 5 | infinity | -0.3 | air |  |
| 6 | 6.745 | 1.82 | 1.83441 / 37.3 | element 3, asphere |
| 7 | -631.314 | 0.2 | air | asphere |
| 8 | 7.195 | 0.89 | 1.497 / 81.5 | element 4 |
| 9 | 25.253 | 0.4 | 1.92286 / 20.9 | element 5 |
| 10 | 4.94 | 1.02 | air |  |
| 11 | -26.424 | 0.91 | 1.55332 / 71.7 | element 6 |
| 12 | -6.003 | 0.5 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 31.422 | 0.7 | 1.48749 / 70.2 | element 7 |
| 15 | 11.445 | d15 | air |  |
| 16 | 19.056 | 1.58 | 1.58313 / 59.4 | element 8 |
| 17 | -27.458 | d17 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 20849.6 | -1.36872E-04 | 3.58016E-06 | -5.57912E-08 | 2.37919E-10 |
| 2 | -1.74447 | 9.63363E-04 | -1.28242E-05 | 3.11214E-07 | -6.95945E-09 |
| 6 | -0.252276 | -2.2413E-04 | -1.53251E-05 | 1.94828E-06 | -2.43788E-07 |
| 7 | 26221.5 | 4.53235E-04 | -6.79749E-06 | 9.66736E-07 | -2.65055E-07 |
| 12 | 0.126999 | -9.26091E-05 | -3.15778E-05 | 1.44876E-06 | -1.26044E-07 |
| 17 | 12.4912 | 3.41144E-04 | -1.25519E-05 | 6.48852E-07 | -1.20994E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.0148 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.9 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.81 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.04 | mm | 0.0482 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.13 | mm | 0.0205 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.84 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 20.85 | mm | 0.0834 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.78 | mm | 0.0151 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.53 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.86364), `ih_3` (calculated 3.99624): the printed height
  is that without distortion.
- **Doubtful value** `bf_3` (calculated 3.76283): printed BF is the tabulated spacing to the image;
  the paraxial focus of the printed data (group focal lengths agree) lies 0.02 mm short of it.

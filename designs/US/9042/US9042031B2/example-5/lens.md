# Zoom lens, 13 elements, 4.42 to 67.77 mm, f/3.16 to 5.85

- lens: US9042031B2/example-5
- source: US9042031B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.42 to 67.77
- f_number: 3.16 to 5.85
- half_field_deg: 37.02 to 3.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 4 aspheric surfaces. The focal length is 4.42 to 67.77 mm at
f/3.16 to 5.85, with a half field of 37.02 to 3.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d23 | d25 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.42 | 3.16 | 37.02 | 0.51 | 11.57 | 13.3 | 0.78 | 7.6 | 6.92 | 0.519971 |
| 2 | 29.69 | 5.15 | 7.44 | 19.24 | 2.01 | 3.65 | 10.44 | 11.12 | 3.4 | 0.532201 |
| 3 | 67.77 | 5.85 | 3.27 | 25.51 | 0.95 | 0.35 | 13.73 | 11.61 | 2.91 | 0.591838 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.533 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 23.129 | 3.3 | 1.48749 / 70.2 | element 2 |
| 3 | 108.394 | 0.1 | air |  |
| 4 | 30.124 | 2.4 | 1.7725 / 49.6 | element 3 |
| 5 | 176.189 | d5 | air |  |
| 6 | 151.976 | 1.05 | 1.85135 / 40.1 | element 4 |
| 7 | 6.659 | 3.84 | air | asphere |
| 8 | -14.597 | 0.65 | 1.883 / 40.8 | element 5 |
| 9 | 21.93 | 0.2 | air |  |
| 10 | 17.534 | 2 | 1.94595 / 18 | element 6 |
| 11 | -35.574 | d11 | air |  |
| 12 | infinity | 7.15 | 1.834 / 37.2 |  |
| 13 | infinity | 0.48 | air |  |
| 14 | -30.246 | 0.6 | 1.883 / 40.8 | element 7 |
| 15 | -56.67 | d15 | air |  |
| 16 | 8.78 | 2.15 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -121.803 | 1.02 | air | asphere |
| 18 | infinity | 1.02 | air | stop |
| 19 | 11.059 | 0.61 | 1.84666 / 23.8 | element 9 |
| 20 | 8.171 | 1.3 | air |  |
| 21 | 13.168 | 3.55 | 1.48749 / 70.2 | element 10 |
| 22 | -6.016 | 0.6 | 1.883 / 40.8 | element 11 |
| 23 | -11.95 | d23 | air |  |
| 24 | -130.666 | 0.7 | 1.48749 / 70.2 | element 12 |
| 25 | 8.359 | d25 | air |  |
| 26 | 12.331 | 3.5 | 1.48749 / 70.2 | element 13, asphere |
| 27 | -24.656 | d27 | air |  |
| 28 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.6 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.0767669 | -1.04295E-04 | -1.9157E-06 | 1.31689E-09 | -1.22263E-09 |
| 16 | 0.197782 | -7.19392E-05 | 7.10755E-08 | -1.48419E-08 | 0 |
| 17 | -136.483 | 9.64577E-05 | 0 | 0 | 0 |
| 26 | 0 | -6.87779E-06 | 9.74986E-07 | -3.24927E-08 | 4.1593E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42 | mm | 0.0177 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.02 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 29.69 | mm | 0.119 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.44 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 67.77 | mm | 0.271 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.27 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.90766): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 0.591838): printed BF 0.50, table gives paraxial focus 0.592
  at the tele end (sensitive to rounding of the variable spaces and radii).

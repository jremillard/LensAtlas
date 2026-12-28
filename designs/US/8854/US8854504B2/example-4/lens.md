# Zoom lens, 8 elements, 18.54 to 53.95 mm, f/3.43 to 5.88

- lens: US8854504B2/example-4
- source: US8854504B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 53.95
- f_number: 3.43 to 5.88
- half_field_deg: 36.38 to 14.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 8 elements and 2 aspheric surfaces. The focal length is 18.54 to 53.95 mm at
f/3.43 to 5.88, with a half field of 36.38 to 14.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 3.43 | 36.38 | 24.58 | 6.09 | 6.54 | 11.66 | 19.47 |
| 2 | 30.48 | 4.2 | 24.14 | 10.34 | 4.81 | 9.93 | 8.39 | 30.15 |
| 3 | 53.95 | 5.88 | 14.21 | 1.48 | 5.46 | 13.65 | 3.39 | 51.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.139 | 1.3 | 1.7859 / 44.2 | element 1 |
| 2 | 14.063 | 6.84 | air |  |
| 3 | -48.686 | 1.1 | 1.7725 / 49.6 | element 2 |
| 4 | 69.198 | 0.25 | air |  |
| 5 | 28.658 | 2 | 1.94595 / 18 | element 3 |
| 6 | 65.207 | d6 | air |  |
| 7 | 25.516 | 2 | 1.58913 / 61.2 | element 4, asphere |
| 8 | -575.299 | d8 | air |  |
| 9 | infinity | 0.6 | air | stop |
| 10 | 22.775 | 0.8 | 1.902 / 25.1 | element 5 |
| 11 | 11.776 | 3.78 | 1.6779 / 55.3 | element 6 |
| 12 | -254.428 | d12 | air |  |
| 13 | -224.057 | 1.2 | 1.497 / 81.5 | element 7 |
| 14 | 27.761 | d14 | air |  |
| 15 | 17.315 | 2.63 | 1.6935 / 53.2 | element 8 |
| 16 | 27.006 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -6.63507E-06 | -2.20287E-09 | 1.82425E-11 | 0 |
| 16 | 0 | 4.35145E-05 | 2.51847E-08 | -1.96248E-10 | 2.18559E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.47 | mm | 0.0779 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.38 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 30.48 | mm | 0.122 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.15 | mm | 0.121 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.14 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 53.95 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.51 | mm | 0.206 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.21 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 12.2767), `ih_2` (calculated 13.2401): the printed height
  is that without distortion.

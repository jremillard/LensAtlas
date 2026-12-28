# Zoom lens, 11 elements, 18.55 to 53.4 mm, f/3.54 to 5.72

- lens: US9250425B2/embodiment-5
- source: US9250425B2
- example: Numerical Embodiment 5, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.55 to 53.4
- f_number: 3.54 to 5.72
- half_field_deg: 39 to 14.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SAMSUNG ELECTRONICS CO., LTD. from the patent "Zoom lens and electronic device
including the same". It has 11 elements and 5 aspheric surfaces. The focal length is 18.55 to 53.4
mm at f/3.54 to 5.72, with a half field of 39 to 14.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 18.55 | 3.54 | 39 | 32.393 | 4.492 | 2.414 | 1.837 |
| 2 | 31.497 | 4.55 | 24.58 | 16.516 | 3.046 | 1.5 | 20.075 |
| 3 | 53.4 | 5.72 | 14.86 | 1.2 | 3.427 | 3.606 | 32.903 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.748 | 1.2 | 1.72916 / 54.67 | element 1 |
| 2 | 16.379 | 9.667 | air |  |
| 3 | 410.696 | 1.2 | 1.58313 / 59.39 | element 2, asphere |
| 4 | 22.268 | 3.91 | air | asphere |
| 5 | 24.505 | 3.634 | 1.8061 / 33.23 | element 3 |
| 6 | 54.109 | d6 | air |  |
| 7 | 17.762 | 3.634 | 1.6935 / 53.19 | element 4, asphere |
| 8 | -70.577 | 0.15 | air | asphere |
| 9 | 34.349 | 0.8 | 1.68893 / 31.08 | element 5 |
| 10 | 18.713 | 2.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 112.977 | 1 | 1.68893 / 31.08 | element 6, asphere |
| 13 | 15.224 | 5 | 1.497 / 81.61 | element 7 |
| 14 | -15.224 | d14 | air |  |
| 15 | -92.748 | 1.845 | 1.84666 / 23.78 | element 8 |
| 16 | -17.079 | 1 | 1.80611 / 40.73 | element 9 |
| 17 | 28.658 | d17 | air |  |
| 18 | 599.698 | 2.323 | 1.72916 / 54.68 | element 10 |
| 19 | -51.416 | 1 | 1.8 / 29.84 | element 11 |
| 20 | -207.675 | 18 | air |  |
| 21 | infinity | 2 | 1.5168 / 64.2 |  |
| 22 | infinity | 3.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 5.92E-05 | -1.71E-07 | 3.83E-10 |
| 4 | 0 | 5.31E-05 | -1.29E-07 | 3.55E-11 |
| 7 | 0 | -3.23E-05 | 2.98E-08 | 2.34E-10 |
| 8 | 0 | -4.14E-06 | 2.42E-07 | -8.37E-10 |
| 12 | 0 | -6.4E-05 | 1.83E-07 | -1.55E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.55 | mm | 0.0742 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.0 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 31.497 | mm | 0.126 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.58 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.86 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

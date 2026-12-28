# Zoom lens, 12 elements, 18.55 to 53.4 mm, f/3.26 to 5.82

- lens: US9250425B2/embodiment-2
- source: US9250425B2
- example: Numerical Embodiment 2, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.55 to 53.4
- f_number: 3.26 to 5.82
- half_field_deg: 38.98 to 14.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SAMSUNG ELECTRONICS CO., LTD. from the patent "Zoom lens and electronic device
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 18.55 to 53.4
mm at f/3.26 to 5.82, with a half field of 38.98 to 14.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 18.55 | 3.26 | 38.98 | 39.016 | 8.652 | 4.303 | 2.055 |
| 2 | 31.489 | 4.48 | 24.84 | 20.557 | 4.283 | 2 | 27.186 |
| 3 | 53.4 | 5.82 | 14.95 | 2.021 | 5.181 | 7.182 | 39.642 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.721 | 1.532 | 1.72 / 43.69 | element 1 |
| 2 | 17.365 | 7.856 | air |  |
| 3 | 180.645 | 1.5 | 1.6935 / 53.19 | element 2, asphere |
| 4 | 28.414 | 9.296 | air | asphere |
| 5 | 38.882 | 3.755 | 1.84666 / 23.78 | element 3 |
| 6 | 81.886 | d6 | air |  |
| 7 | 22.886 | 3.49 | 1.72 / 43.69 | element 4 |
| 8 | -117.145 | 1.335 | air |  |
| 9 | 45.289 | 3.231 | 1.51633 / 64.07 | element 5, asphere |
| 10 | -27.129 | 1 | 1.72047 / 34.71 | element 6 |
| 11 | 27.129449 | 2 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 37.748 | 0.8 | 1.69895 / 30.13 | element 7 |
| 14 | 14.758 | 4.948 | 1.51633 / 64.07 | element 8 |
| 15 | -25.712 | d15 | air | asphere |
| 16 | -212.454 | 1.984 | 1.84666 / 23.78 | element 9 |
| 17 | -20.235 | 0.794 | 1.834 / 37.16 | element 10 |
| 18 | 45.49 | d18 | air |  |
| 19 | 46.084 | 4.105 | 1.48749 / 70.24 | element 11 |
| 20 | -46.084 | 1.3 | 1.72047 / 34.71 | element 12 |
| 21 | 3171.0942 | 18.011 | air |  |
| 22 | infinity | 2 | 1.5168 / 64.2 |  |
| 23 | infinity | 3.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.9E-05 | -8.58E-08 | 9.26E-11 |
| 4 | 0 | 2.05E-05 | -9.69E-08 | -2.79E-11 |
| 9 | 0 | -1.65E-05 | -2.22E-08 | 9.92E-11 |
| 15 | 0 | 1.8E-05 | -1.59E-09 | 1.68E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.55 | mm | 0.0742 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.98 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 31.489 | mm | 0.126 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.84 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.95 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

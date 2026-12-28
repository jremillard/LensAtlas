# Zoom lens, 16 elements, 72.27 to 193.89 mm, f/4.08 to 4.12

- lens: US11448862B2/embodiment-1
- source: US11448862B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.27 to 193.89
- f_number: 4.08 to 4.12
- half_field_deg: 16.67 to 6.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus including the
same". It has 16 elements with spherical surfaces only. The focal length is 72.27 to 193.89 mm at
f/4.08 to 4.12, with a half field of 16.67 to 6.37 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d17 | d22 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.27 | 4.08 | 16.67 | 1.04 | 14.15 | 5.42 | 9.21 | 18.91 | 15.94 | 14.44 |
| 2 | 135.02 | 4.08 | 9.1 | 39.38 | 7.9 | 9.82 | 4.8 | 9.71 | 21.59 | 24.23 |
| 3 | 193.89 | 4.12 | 6.37 | 56.66 | 3.56 | 13.52 | 1.11 | 2.24 | 27.98 | 29.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.644 | 5 | 1.48749 / 70.2 | element 1 |
| 2 | 729.457 | 0.15 | air |  |
| 3 | 118.536 | 1.72 | 1.6134 / 44.3 | element 2 |
| 4 | 44.444 | 7.63 | 1.497 / 81.5 | element 3 |
| 5 | 701.885 | d5 | air |  |
| 6 | infinity | 1.55 | air |  |
| 7 | 61.503 | 1.45 | 1.51633 / 64.1 | element 4 |
| 8 | 30.444 | 4.9 | air |  |
| 9 | -46.693 | 1.45 | 1.54072 / 47.2 | element 5 |
| 10 | 42.46 | 2.4 | 2.00069 / 25.5 | element 6 |
| 11 | 129.562 | d11 | air |  |
| 12 | infinity | 0.27 | air | stop |
| 13 | 30.808 | 5.46 | 1.497 / 81.5 | element 7 |
| 14 | -114.56 | d14 | air |  |
| 15 | -34.891 | 0.76 | 1.76385 / 48.5 | element 8 |
| 16 | 21.946 | 5.06 | 1.8061 / 40.7 | element 9 |
| 17 | -157.249 | d17 | air |  |
| 18 | 215.866 | 0.86 | 2.0509 / 26.9 | element 10 |
| 19 | 32.638 | 6.46 | 1.497 / 81.5 | element 11 |
| 20 | -41.283 | 0.15 | air |  |
| 21 | 40.548 | 4.63 | 1.83481 / 42.7 | element 12 |
| 22 | -194.106 | d22 | air |  |
| 23 | -110.386 | 0.9 | 1.83481 / 42.7 | element 13 |
| 24 | 32.543 | 3.04 | 1.72825 / 28.5 | element 14 |
| 25 | 77.918 | d25 | air |  |
| 26 | -27.078 | 1.55 | 1.497 / 81.5 | element 15 |
| 27 | -77.278 | 0.15 | air |  |
| 28 | 133.694 | 2.87 | 1.85478 / 24.8 | element 16 |
| 29 | -465.663 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.27 | mm | 0.289 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.67 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 135.02 | mm | 0.54 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.1 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 193.89 | mm | 0.776 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.37 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 22.1162), `ih_3` (calculated 22.2257): the printed height
  is that without distortion.

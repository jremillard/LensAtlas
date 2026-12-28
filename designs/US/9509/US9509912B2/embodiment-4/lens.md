# Zoom lens, 14 elements, 55 to 242 mm, f/4.16 to 5.88

- lens: US9509912B2/embodiment-4
- source: US9509912B2
- example: Numerical Embodiment 4, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55 to 242
- f_number: 4.16 to 5.88
- half_field_deg: 13.95 to 3.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements with spherical surfaces only. The focal length is 55 to 242
mm at f/4.16 to 5.88, with a half field of 13.95 to 3.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 55 | 4.16 | 13.95 | 7 | 30.11 | 23.11 | 4 | 43.47 |
| 2 | 137 | 5.75 | 6.69 | 33.98 | 8.11 | 17.74 | 7.8 | 67.04 |
| 3 | 242 | 5.88 | 3.23 | 58 | 1 | 19.07 | 2 | 78.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.876 | 3.06 | 1.48749 / 70.2 | element 1 |
| 2 | 526.699 | 0.15 | air |  |
| 3 | 91.482 | 1.5 | 1.59271 / 35.3 | element 2 |
| 4 | 46.566 | 6.92 | 1.497 / 81.5 | element 3 |
| 5 | -457.579 | d5 | air |  |
| 6 | 1220.841 | 1 | 1.71659 / 55.5 | element 4 |
| 7 | 19.681 | 2.43 | 1.80809 / 22.8 | element 5 |
| 8 | 39.993 | 2.51 | air |  |
| 9 | -36.479 | 1.2 | 1.78879 / 47.6 | element 6 |
| 10 | -257.07 | d10 | air |  |
| 11 | infinity | 1.26 | air | stop |
| 12 | 99.885 | 2.41 | 1.736 / 48.7 | element 7 |
| 13 | -67.545 | 5 | air |  |
| 14 | 34.882 | 5.68 | 1.497 / 81.5 | element 8 |
| 15 | -44.225 | 1 | 1.90366 / 31.3 | element 9 |
| 16 | 179.893 | d16 | air |  |
| 17 | 309.116 | 1.5 | 1.84586 / 24.5 | element 10 |
| 18 | 39.894 | 1.15 | air |  |
| 19 | 105.376 | 4.55 | 1.51726 / 52.5 | element 11 |
| 20 | -40.778 | 0.5 | air |  |
| 21 | 28.874 | 3.82 | 1.57108 / 39 | element 12 |
| 22 | 4114.716 | d22 | air |  |
| 23 | -140.662 | 1.81 | 1.66336 / 31.1 | element 13 |
| 24 | -41.765 | 4.55 | air |  |
| 25 | -33.416 | 0.7 | 1.62449 / 62.8 | element 14 |
| 26 | 44.523 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55 | mm | 0.22 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.47 | mm | 0.174 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.95 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 137 | mm | 0.548 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 67.04 | mm | 0.268 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.69 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 242 | mm | 0.968 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.61 | mm | 0.314 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.23 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 13.3392): the printed height is that without distortion.
- **Doubtful value** `ih_2` (calculated 16.2457): the printed height may be that of the image
  sensor, or a rounded field angle.

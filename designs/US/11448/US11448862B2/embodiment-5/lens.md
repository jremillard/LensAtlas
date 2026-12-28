# Zoom lens, 13 elements, 103.39 to 387.69 mm, f/5.77 to 8.24

- lens: US11448862B2/embodiment-5
- source: US11448862B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.39 to 387.69
- f_number: 5.77 to 8.24
- half_field_deg: 11.82 to 3.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus including the
same". It has 13 elements with spherical surfaces only. The focal length is 103.39 to 387.69 mm at
f/5.77 to 8.24, with a half field of 11.82 to 3.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 103.39 | 5.77 | 11.82 | 12.08 | 22.83 | 35.39 | 26.08 | 16.38 | 13.85 |
| 2 | 196.91 | 7.1 | 6.27 | 48.63 | 17.97 | 20.84 | 14.86 | 27.6 | 33.27 |
| 3 | 387.69 | 8.24 | 3.19 | 82.08 | 2.81 | 11.77 | 1.71 | 40.74 | 57.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.654 | 4 | 1.497 / 81.5 | element 1 |
| 2 | -703.912 | 0.1 | air |  |
| 3 | 86.1 | 1.9 | 1.90366 / 31.3 | element 2 |
| 4 | 60.976 | 5.18 | 1.497 / 81.5 | element 3 |
| 5 | 215.826 | d5 | air |  |
| 6 | infinity | 5.36 | air |  |
| 7 | -109.58 | 1.15 | 1.8042 / 46.5 | element 4 |
| 8 | 26.174 | 2.38 | 2.00069 / 25.5 | element 5 |
| 9 | 58.357 | d9 | air |  |
| 10 | infinity | 0.27 | air | stop |
| 11 | 42.804 | 4.9 | 1.497 / 81.5 | element 6 |
| 12 | -25.433 | 0.49 | air |  |
| 13 | -25.227 | 1 | 1.83481 / 42.7 | element 7 |
| 14 | -53.458 | d14 | air |  |
| 15 | -187.24 | 0.95 | 1.963 / 24.1 | element 8 |
| 16 | 61.641 | 0.27 | air |  |
| 17 | 94.276 | 3.65 | 1.54072 / 47.2 | element 9 |
| 18 | -39.393 | 0.15 | air |  |
| 19 | 54.961 | 2.1 | 1.95375 / 32.3 | element 10 |
| 20 | 287.68 | d20 | air |  |
| 21 | -507.302 | 2.77 | 1.85896 / 22.7 | element 11 |
| 22 | -45.863 | 1.2 | 1.72916 / 54.7 | element 12 |
| 23 | 35.643 | d23 | air |  |
| 24 | -41.056 | 1 | 2.001 / 29.1 | element 13 |
| 25 | -55.222 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.39 | mm | 0.414 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.82 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 196.91 | mm | 0.788 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.27 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 387.69 | mm | 1.55 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.19 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 22.8799), `ih_2` (calculated 22.5849), `ih_3` (calculated
  22.2265): the printed height is that without distortion.

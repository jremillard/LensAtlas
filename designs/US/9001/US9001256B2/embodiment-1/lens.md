# Zoom lens, 24 elements, 10 to 350 mm, f/2 to 3.8

- lens: US9001256B2/embodiment-1
- source: US9001256B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 350
- f_number: 2 to 3.8
- half_field_deg: 28.81 to 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 24 elements with spherical surfaces only. The focal length is 10 to 350
mm at f/2 to 3.8, with a half field of 28.81 to 0.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d14 | d22 | d25 |
|---|---|---|---|---|---|---|
| 1 | 10 | 2 | 28.81 | 0.99 | 117.47 | 4 |
| 2 | 60 | 1.99 | 5.24 | 81.5 | 26.7 | 14.26 |
| 3 | 350 | 3.8 | 0.9 | 108.42 | 13.11 | 0.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -603.508 | 4 | 1.7725 / 49.6 | element 1 |
| 2 | 203.98 | 1 | air |  |
| 3 | 190.378 | 9.22 | 1.78472 / 25.7 | element 2 |
| 4 | 458.902 | 2 | air |  |
| 5 | 639.893 | 10.65 | 1.59522 / 67.7 | element 3 |
| 6 | -376.889 | 0.12 | air |  |
| 7 | 430.923 | 2.68 | 1.78472 / 25.7 | element 4 |
| 8 | 139.312 | 2.08 | air |  |
| 9 | 146.759 | 16.47 | 1.43387 / 95.1 | element 5 |
| 10 | -415.71 | 22.03 | air |  |
| 11 | 146.303 | 12 | 1.43387 / 95.1 | element 6 |
| 12 | -2020.069 | 0.12 | air |  |
| 13 | 101.079 | 10.07 | 1.5924 / 68.3 | element 7 |
| 14 | 248.174 | d14 | air |  |
| 15 | 130.159 | 1 | 1.816 / 46.6 | element 8 |
| 16 | 18.584 | 6.82 | air |  |
| 17 | -101.467 | 6.48 | 1.80518 / 25.4 | element 9 |
| 18 | -17.851 | 1 | 1.816 / 46.6 | element 10 |
| 19 | 113.153 | 0.25 | air |  |
| 20 | 29.904 | 6.97 | 1.56732 / 42.8 | element 11 |
| 21 | -60.402 | 1 | 1.883 / 40.8 | element 12 |
| 22 | 134.809 | d22 | air |  |
| 23 | -45.021 | 1 | 1.79952 / 42.2 | element 13 |
| 24 | 57.41 | 3.41 | 1.92286 / 21.3 | element 14 |
| 25 | 897.958 | d25 | air |  |
| 26 | infinity | 1.3 | air | stop |
| 27 | 1384.436 | 5.25 | 1.62041 / 60.3 | element 15 |
| 28 | -51.145 | 0.2 | air |  |
| 29 | 110.521 | 4.21 | 1.51823 / 58.9 | element 16 |
| 30 | -161.931 | 0.2 | air |  |
| 31 | 43.436 | 9.1 | 1.48749 / 70.2 | element 17 |
| 32 | -61.248 | 1.5 | 1.834 / 37.2 | element 18 |
| 33 | 91.884 | 42.5 | air |  |
| 34 | -9205.397 | 4.94 | 1.51823 / 58.9 | element 19 |
| 35 | -54.256 | 0.7 | air |  |
| 36 | 68.482 | 1.5 | 1.79952 / 42.2 | element 20 |
| 37 | 29.516 | 6.45 | 1.51823 / 59 | element 21 |
| 38 | 188.141 | 0.33 | air |  |
| 39 | 33.043 | 7.87 | 1.48749 / 70.2 | element 22 |
| 40 | -67.049 | 1.5 | 1.7859 / 44.2 | element 23 |
| 41 | 122.181 | 3.87 | air |  |
| 42 | -148.214 | 2.04 | 1.51823 / 58.9 | element 24 |
| 43 | -125.866 | 5.5 | air |  |
| 44 | infinity | 37.5 | 1.60342 / 38 |  |
| 45 | infinity | 20.25 | 1.51633 / 64.2 |  |
| 46 | infinity | 8.55 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.55 | mm | 0.0342 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.81 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.55 | mm | 0.0342 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.24 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 350 | mm | 1.4 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.55 | mm | 0.175 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.9 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.35803), `ih_2` (calculated 5.61257): the printed height
  is that without distortion.

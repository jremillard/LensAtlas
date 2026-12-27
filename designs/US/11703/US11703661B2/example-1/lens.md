# Camera lens, 17 elements, 102.15 mm, f/3.24

- lens: US11703661B2/example-1
- source: US11703661B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.15
- f_number: 3.24
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus". It
has 17 elements with spherical surfaces only. The focal length is 102.15 mm at f/3.24.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.313 | 6.92 | 1.6779 / 55.3 | element 1 |
| 2 | -152.96 | 0.15 | air |  |
| 3 | 61.88 | 5.72 | 1.734 / 51.5 | element 2 |
| 4 | 206.744 | 5.29 | air |  |
| 5 | -146.162 | 1.8 | 1.72825 / 28.5 | element 3 |
| 6 | 49.555 | 1.6 | air |  |
| 7 | 53.144 | 4.3 | 1.497 / 81.5 | element 4 |
| 8 | -510.338 | 0.3 | air |  |
| 9 | 79.83 | 5.32 | 1.53775 / 74.7 | element 5 |
| 10 | -158.221 | 1.5 | air |  |
| 11 | -135.574 | 1.4 | 1.713 / 53.9 | element 6 |
| 12 | 37.561 | 4.6 | air |  |
| 13 | -117.058 | 1.35 | 1.62299 / 58.2 | element 7 |
| 14 | 37.639 | 3.08 | 1.78472 / 25.7 | element 8 |
| 15 | 439.165 | 28.37 | air |  |
| 16 | infinity | 2.14 | air |  |
| 17 | infinity | 0.5 | air | stop |
| 18 | 108.731 | 4.97 | 1.6935 / 50.8 | element 9 |
| 19 | -69.916 | 0.5 | air |  |
| 20 | 100.472 | 5.44 | 1.618 / 63.3 | element 10 |
| 21 | -52.788 | 1.9 | 1.8515 / 40.8 | element 11 |
| 22 | -100.215 | 8.36 | air |  |
| 23 | -51.096 | 1.45 | 1.95375 / 32.3 | element 12 |
| 24 | 89.584 | 8.5 | air |  |
| 25 | 94.262 | 4.52 | 1.6134 / 44.3 | element 13 |
| 26 | -45.409 | 21.92 | air |  |
| 27 | 197.018 | 5.19 | 1.717 / 47.9 | element 14 |
| 28 | -33.815 | 1.6 | 2.001 / 29.1 | element 15 |
| 29 | -309.84 | 3 | air |  |
| 30 | -69.269 | 1.5 | 1.762 / 40.1 | element 16 |
| 31 | 33.742 | 5.34 | 2.001 / 29.1 | element 17 |
| 32 | 100.172 | 10 | air |  |
| 33 | infinity | 1.26 | 1.51633 / 64 |  |
| 34 | infinity | 3.95 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.15 | mm | 0.409 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.78 | mm | 0.0511 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 3.94049). The patent means something else, or the number was misread.

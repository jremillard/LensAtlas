# Telephoto lens, 18 elements, 294.032 mm, f/4.09

- lens: US9297984B2/example-3
- source: US9297984B2
- example: Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294.032
- f_number: 4.09
- half_field_deg: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus using the same". It has 18 elements with spherical surfaces only. The focal length is
294.032 mm at f/4.09, with a half field of 2.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.537 | 5.2 | 1.48749 / 70.23 | element 1 |
| 2 | 2910.618 | 18.098 | air |  |
| 3 | 65 | 11 | 1.48749 / 70.23 | element 2 |
| 4 | 588.917 | 2 | 1.7725 / 49.6 | element 3 |
| 5 | 212.141 | 31.5 | air |  |
| 6 | 69.815 | 2 | 1.8044 / 39.59 | element 4 |
| 7 | 37.924 | 9.2 | 1.43875 / 94.93 | element 5 |
| 8 | 434.246 | 1.711 | air |  |
| 9 | infinity | 0.1 | air |  |
| 10 | 43.603 | 8.5 | 1.43875 / 94.93 | element 6 |
| 11 | -161.049 | 2 | 1.7725 / 49.6 | element 7 |
| 12 | 55.257 | 2 | air |  |
| 13 | infinity | 9.352 | air |  |
| 14 | 307.448 | 3 | 1.8081 / 22.76 | element 8 |
| 15 | -274.895 | 10.557 | air |  |
| 16 | infinity | 8.545 | air | stop |
| 17 | 280.313 | 2.6 | 1.834 / 37.16 | element 9 |
| 18 | -65.868 | 0.1 | air |  |
| 19 | -65.868 | 0.9 | 1.755 / 52.32 | element 10 |
| 20 | 30.383 | 21.268 | air |  |
| 21 | 26.08 | 1 | 1.84666 / 23.78 | element 11 |
| 22 | 19.668 | 4.9 | 1.53996 / 59.46 | element 12 |
| 23 | 168.839 | 0.1 | air |  |
| 24 | infinity | 4.218 | air |  |
| 25 | 97.746 | 3.3 | 1.84666 / 23.78 | element 13 |
| 26 | -40.187 | 0.1 | air |  |
| 27 | -40.187 | 0.9 | 1.7725 / 49.6 | element 14 |
| 28 | 22.475 | 3.722 | air |  |
| 29 | -33.295 | 0.8 | 1.72916 / 54.68 | element 15 |
| 30 | 241.876 | 5.718 | air |  |
| 31 | 52.47 | 5.5 | 1.6398 / 34.46 | element 16 |
| 32 | -54.148 | 3.779 | air |  |
| 33 | 57.978 | 7 | 1.53172 / 48.84 | element 17 |
| 34 | -31.015 | 1.5 | 1.92286 / 18.9 | element 18 |
| 35 | -71.45 | 36.300854 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294.032 | mm | 1.18 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 36.3 | mm | 0.147 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.2 deg | 11.45 | mm | 0.229 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 11.1852): the printed height is that without distortion.

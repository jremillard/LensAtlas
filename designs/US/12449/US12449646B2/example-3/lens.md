# Telephoto lens, 17 elements, 131 mm, f/1.85

- lens: US12449646B2/example-3
- source: US12449646B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 131
- f_number: 1.85
- half_field_deg: 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus having the same". It has 17 elements with spherical surfaces only. The focal length is 131
mm at f/1.85, with a half field of 9.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.498 | 6.69 | 1.92286 / 20.9 | element 1 |
| 2 | 235.625 | 0.2 | air |  |
| 3 | 60.577 | 8.82 | 1.497 / 81.5 | element 2 |
| 4 | 168.618 | 0.55 | air |  |
| 5 | 52.534 | 9.97 | 1.497 / 81.5 | element 3 |
| 6 | 275.648 | 3.08 | 1.78472 / 25.7 | element 4 |
| 7 | 34.757 | 2.85 | air |  |
| 8 | 46.066 | 10.13 | 1.497 / 81.5 | element 5 |
| 9 | -139.533 | 2.2 | 1.8061 / 33.3 | element 6 |
| 10 | -826.909 | 3.3 | air |  |
| 11 | infinity | 3.05 | air | stop |
| 12 | -5044.109 | 1.28 | 1.59349 / 67 | element 7 |
| 13 | 36.577 | 22.6 | air |  |
| 14 | 99.29 | 1.28 | 1.94594 / 18 | element 8 |
| 15 | 40.678 | 4.71 | 1.6516 / 58.5 | element 9 |
| 16 | -208.565 | 1.8 | air |  |
| 17 | -235.148 | 2.58 | 1.94594 / 18 | element 10 |
| 18 | -56.256 | 0.95 | air |  |
| 19 | -61.19 | 1.16 | 2.001 / 29.1 | element 11 |
| 20 | 73.431 | 2 | air |  |
| 21 | 44.132 | 8.83 | 1.804 / 46.5 | element 12 |
| 22 | -36.777 | 1.4 | 1.8 / 29.8 | element 13 |
| 23 | 62.842 | 4.54 | air |  |
| 24 | 51.842 | 7.88 | 1.80518 / 25.5 | element 14 |
| 25 | -72.292 | 0.2 | air |  |
| 26 | -157.559 | 1.72 | 1.497 / 81.5 | element 15 |
| 27 | 38.035 | 3.34 | air |  |
| 28 | 48.774 | 3.41 | 1.92286 / 20.9 | element 16 |
| 29 | 115.741 | 11.05 | air |  |
| 30 | -26.93 | 1.64 | 1.62299 / 58.2 | element 17 |
| 31 | -46.796 | 13 | air |  |
| 32 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 33 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 131 | mm | 0.524 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.79 | mm | 0.0655 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.38 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.3009): the printed height is that without distortion.

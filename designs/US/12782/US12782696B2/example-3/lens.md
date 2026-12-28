# Camera lens, 7 elements, 15.38 mm, f/1.62

- lens: US12782696B2/example-3
- source: US12782696B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.38
- f_number: 1.62
- half_field_deg: 17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAMRON CO., LTD. from the patent "Optical system, imaging device, and moving body".
It has 7 elements with spherical surfaces only. The focal length is 15.38 mm at f/1.62, with a half
field of 17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.9283 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 37.4558 | 0.2 | air |  |
| 3 | 14.8826 | 1.56 | 1.801 / 49.35 | element 2 |
| 4 | 25.9267 | 1.6 | air |  |
| 5 | -74.7966 | 0.6 | 1.66083 / 25.44 | element 3 |
| 6 | 9.0588 | 1.09 | air |  |
| 7 | infinity | 4.823 | air | stop |
| 8 | 11.8228 | 3.698 | 1.84796 / 42.67 | element 4 |
| 9 | -95.0613 | 3.03 | air |  |
| 10 | 18.2705 | 3.99 | 1.74443 / 49.26 | element 5 |
| 11 | -6.8304 | 1 | 1.85451 / 25.15 | element 6 |
| 12 | -40.6708 | 1.541 | air |  |
| 13 | -8.52 | 0.6 | 1.71048 / 32.52 | element 7 |
| 14 | 1001.8088 | 0.38 | air |  |
| 15 | infinity | 0.5 | 1.56883 / 56.04 |  |
| 16 | infinity | 1 | air |  |
| 17 | infinity | 0.5 | 1.56883 / 56.04 |  |
| 18 | infinity | 0.112 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.38 | mm | 0.0615 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.125 | mm | 0.0085 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.0 deg | 4.702 | mm | 0.094 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 4.57369): the printed height is that without distortion.

# Camera lens, 7 elements, 15.4 mm, f/1.6

- lens: US12782696B2/example-5
- source: US12782696B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.4
- f_number: 1.6
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAMRON CO., LTD. from the patent "Optical system, imaging device, and moving body".
It has 7 elements with spherical surfaces only. The focal length is 15.4 mm at f/1.6, with a half
field of 17.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.1852 | 1.602 | 1.8108 / 46.5 | element 1 |
| 2 | 65.0858 | 0.2 | air |  |
| 3 | 11.3761 | 1.56 | 1.89126 / 40.8 | element 2 |
| 4 | 13.9166 | 1.42 | air |  |
| 5 | -17.5996 | 0.6 | 1.73902 / 32.23 | element 3 |
| 6 | 10.4013 | 1.474 | air |  |
| 7 | infinity | 1.566 | air | stop |
| 8 | 15.1455 | 3.464 | 1.89126 / 40.8 | element 4 |
| 9 | -26.1438 | 0.885 | air |  |
| 10 | 17.0821 | 4.45 | 1.62172 / 63.39 | element 5 |
| 11 | -7.4849 | 2.5 | 1.86746 / 25.15 | element 6 |
| 12 | -14.3048 | 3.833 | air |  |
| 13 | -7.0976 | 0.797 | 1.69804 / 31.14 | element 7 |
| 14 | -25.4844 | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 16 | infinity | 2.572 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 1.077 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.4 | mm | 0.0616 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.785 | mm | 0.0191 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.5 deg | 4.856 | mm | 0.0971 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 4.70543): the printed height is that without distortion.

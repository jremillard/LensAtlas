# Camera lens, 8 elements, 7.839 mm, f/3.6

- lens: US8587877B2/table-3
- source: US8587877B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.839
- f_number: 3.6
- half_field_deg: 44.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Imaging optical system, interchangeable lens
apparatus and camera system". It has 8 elements with spherical surfaces only. The focal length is
7.839 mm at f/3.6, with a half field of 44.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.323 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 13.889 | 6.831 | air |  |
| 3 | 72.755 | 2 | 1.713 / 53.9 | element 2 |
| 4 | 8.108 | 8.015 | air |  |
| 5 | 19.814 | 6.3 | 1.84666 / 23.8 | element 3 |
| 6 | -500 | 1.761 | air |  |
| 7 | infinity | 2.097 | air | stop |
| 8 | -26.81 | 4.4 | 1.713 / 53.9 | element 4 |
| 9 | -14.932 | 0.15 | air |  |
| 10 | 61.554 | 4.3 | 1.618 / 63.4 | element 5 |
| 11 | -7.66 | 0.824 | 1.84666 / 23.8 | element 6 |
| 12 | -17.322 | 2.564 | air |  |
| 13 | -18.819 | 0.8 | 1.84666 / 23.8 | element 7 |
| 14 | -29.367 | 3.958 | air |  |
| 15 | 192.518 | 3 | 1.618 / 63.4 | element 8 |
| 16 | -27.082 | 15.073337 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.839 | mm | 0.0314 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.072 | mm | 0.0603 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.95 deg | 10.822 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 6.00323). The patent means something else, or the number was misread.

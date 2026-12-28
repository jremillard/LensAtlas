# Camera lens, 7 elements, 26.263 mm, f/1.86

- lens: US8503096B2/example-6
- source: US8503096B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.263
- f_number: 1.86
- half_field_deg: 22.98
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Inner focus lens, interchangeable lens
apparatus and camera system". It has 7 elements with spherical surfaces only. The focal length is
26.263 mm at f/1.86, with a half field of 22.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.9788 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.9096 | 3.4876 | 1.83481 / 42.7 | element 1 |
| 2 | 73.3167 | 0.15 | air |  |
| 3 | 19.6071 | 1 | 1.48749 / 70.4 | element 2 |
| 4 | 9.2446 | 5.3859 | air |  |
| 5 | infinity | 5.4789 | air | stop |
| 6 | -8.7766 | 0.72 | 1.74463 / 25.4 | element 3 |
| 7 | -133.0014 | 4.3238 | 1.883 / 40.8 | element 4 |
| 8 | -12.7051 | 0.15 | air |  |
| 9 | 92.0218 | 2.988 | 1.83481 / 42.7 | element 5 |
| 10 | -34.0747 | 1.51 | air |  |
| 11 | 109.1233 | 0.8024 | 1.69419 / 27.6 | element 6 |
| 12 | 19.1924 | 6.6985 | air |  |
| 13 | 30.6859 | 4.1208 | 1.7725 / 49.6 | element 7 |
| 14 | -88.8159 | 19.846721 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.2626 | mm | 0.105 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 19.84693 | mm | 0.0794 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.9788 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

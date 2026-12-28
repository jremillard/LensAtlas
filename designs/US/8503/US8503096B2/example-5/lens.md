# Camera lens, 7 elements, 50 mm, f/1.85

- lens: US8503096B2/example-5
- source: US8503096B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 1.85
- half_field_deg: 12.06
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Inner focus lens, interchangeable lens
apparatus and camera system". It has 7 elements with spherical surfaces only. The focal length is 50
mm at f/1.85, with a half field of 12.06 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.0593 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.3911 | 8.7 | 1.86727 / 41.4 | element 1 |
| 2 | 106.0505 | 0.3 | air |  |
| 3 | 22.3412 | 1.96 | 1.60227 / 34.4 | element 2 |
| 4 | 15.1948 | 11.1202 | air |  |
| 5 | infinity | 5.75 | air | stop |
| 6 | -18.2099 | 1.15 | 1.79315 / 23.8 | element 3 |
| 7 | 45.7864 | 1.4908 | air |  |
| 8 | 63.0585 | 6.454 | 1.883 / 40.8 | element 4 |
| 9 | -24.2775 | 0.1 | air |  |
| 10 | 49.1947 | 4.9 | 1.883 / 40.8 | element 5 |
| 11 | 1674.4305 | 2.5 | air |  |
| 12 | -220.097 | 0.98 | 1.60463 / 34.1 | element 6 |
| 13 | 23.5913 | 11.6581 | air |  |
| 14 | 78.4936 | 3.2966 | 1.883 / 40.8 | element 7 |
| 15 | -51.5684 | 25.618224 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 25.61839 | mm | 0.102 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.0593 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

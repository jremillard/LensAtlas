# Wide-angle lens, 9 elements, 0.415 mm, f/5

- lens: US11906712B2/example-11
- source: US11906712B2
- example: Example 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.415
- f_number: 5
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system, image pickup
apparatus, and image pickup system". It has 9 elements with spherical surfaces only. The focal
length is 0.415 mm at f/5, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.4 | 0.45 | 1.883 / 40.7 | element 1 |
| 2 | 1.092 | 1.245 | air |  |
| 3 | -12.942 | 0.4 | 1.883 / 40.7 | element 2 |
| 4 | 2.024 | 0.305 | air |  |
| 5 | infinity | 0.5 | 1.883 / 40.7 |  |
| 6 | infinity | 2.8 | 1.883 / 40.7 |  |
| 7 | infinity | 0.1 | air |  |
| 8 | 2.373 | 0.3 | 1.883 / 40.7 | element 3 |
| 9 | 0.939 | 0.567 | 1.6989 / 30.1 | element 4 |
| 10 | -3.62 | 0.05 | air |  |
| 11 | infinity | 0.05 | air | stop |
| 12 | 1.255 | 0.4 | 1.9229 / 18.9 | element 5 |
| 13 | 0.697 | 0.595 | 1.4387 / 94.9 | element 6 |
| 14 | -1.634 | 0.1 | air |  |
| 15 | -14.592 | 0.681 | 1.883 / 40.7 | element 7 |
| 16 | -0.719 | 0.4 | 1.8052 / 25.4 | element 8 |
| 17 | -19.699 | 0.102 | air |  |
| 18 | -17.286 | 0.544 | 1.883 / 40.7 | element 9 |
| 19 | -3.616 | 0.3 | air |  |
| 20 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 21 | infinity | 0.03 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.415 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 70.0 deg | 0.5 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.

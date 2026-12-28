# Camera lens, 17 elements, 57.404 mm, f/2.5

- lens: US8699139B2/example-8
- source: US8699139B2
- example: Practical Example 8, TABLE-US-00009 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 57.404
- f_number: 2.5
- half_field_deg: 19.21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Variable-focal-length
projection lens system and projection apparatus". It has 17 elements with spherical surfaces only.
The focal length is 57.404 mm at f/2.5, with a half field of 19.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 45000 from surface 1.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.207 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.676 | 13.16 | 1.5168 / 64.2 | element 1 |
| 2 | -9365.927 | 0.5 | air |  |
| 3 | 133.617 | 4.675 | 1.497 / 81.61 | element 2 |
| 4 | 61.897 | 22.049 | air |  |
| 5 | -258.22 | 3.723 | 1.757 / 47.73 | element 3 |
| 6 | 104.445 | 10.866 | air |  |
| 7 | -311.434 | 4.977 | 1.497 / 81.61 | element 4 |
| 8 | 169.469 | 42.66 | air |  |
| 9 | -352.08 | 5.806 | 1.6727 / 32.17 | element 5 |
| 10 | 143.422 | 2.454 | air |  |
| 11 | 155.035 | 14.512 | 1.744 / 44.9 | element 6 |
| 12 | -117.494 | 68.887 | air |  |
| 13 | -88.784 | 3.143 | 1.51742 / 52.16 | element 7 |
| 14 | 227.781 | 3.642 | air |  |
| 15 | 665.23 | 6.319 | 1.497 / 81.61 | element 8 |
| 16 | -130.16 | 1.571 | air |  |
| 17 | 222.799 | 8.682 | 1.497 / 81.61 | element 9 |
| 18 | -116.901 | 85.598 | air |  |
| 19 | infinity | 3.724 | air | stop |
| 20 | -207.255 | 2.657 | 1.497 / 81.61 | element 10 |
| 21 | 78.275 | 2.104 | air |  |
| 22 | 79.598 | 6.741 | 1.8061 / 40.73 | element 11 |
| 23 | -10349.824 | 73.267 | air |  |
| 24 | -60.522 | 2.292 | 1.883 / 40.8 | element 12 |
| 25 | 188.255 | 2.701 | air |  |
| 26 | 277.921 | 7.612 | 1.497 / 81.61 | element 13 |
| 27 | -86.568 | 0.2 | air |  |
| 28 | 175.504 | 11.753 | 1.497 / 81.61 | element 14 |
| 29 | -75.308 | 0.2 | air |  |
| 30 | 323.871 | 4.519 | 1.8042 / 46.49 | element 15 |
| 31 | 75.015 | 3.007 | air |  |
| 32 | 84.921 | 10.679 | 1.497 / 81.61 | element 16 |
| 33 | -260.719 | 0.7 | air |  |
| 34 | 111.717 | 8.276 | 1.497 / 81.61 | element 17 |
| 35 | -423.445 | 19.078 | air |  |
| 36 | infinity | 116.5 | 1.5168 / 64.2 |  |
| 37 | infinity | 5 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.45 |  |
| 39 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57.404 | mm | 0.23 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.207 deg | 20 | mm | 0.4 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.

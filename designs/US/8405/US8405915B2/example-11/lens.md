# Camera lens, 21 elements, 81.6 mm, f/4.6

- lens: US8405915B2/example-11
- source: US8405915B2
- example: Example 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 81.6
- f_number: 4.6
- half_field_deg: 14.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
zooming optical system manufacturing method". It has 21 elements with spherical surfaces only. The
focal length is 81.6 mm at f/4.6, with a half field of 14.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.3733 | 3.1 | 1.79952 / 42.3 | element 1 |
| 2 | 77.942 | 8 | 1.49782 / 82.6 | element 2 |
| 3 | 590.7966 | 0.1 | air |  |
| 4 | 100.3294 | 7.4 | 1.49782 / 82.6 | element 3 |
| 5 | -2177.7042 | 14.3225 | air |  |
| 6 | 91.1424 | 2.8 | 1.84666 / 23.8 | element 4 |
| 7 | 67.499 | 7.2 | 1.58913 / 61.2 | element 5 |
| 8 | 298.4027 | 2.4826 | air |  |
| 9 | 1907.8176 | 1.9 | 1.816 / 46.6 | element 6 |
| 10 | 67.8056 | 2.9 | air |  |
| 11 | -232.6022 | 1.9 | 1.755 / 52.3 | element 7 |
| 12 | 34.7446 | 6.4 | 1.80809 / 22.8 | element 8 |
| 13 | -1904.1548 | 1.9 | air |  |
| 14 | -87.0849 | 1.9 | 1.816 / 46.6 | element 9 |
| 15 | 64.3866 | 49.8066 | air |  |
| 16 | 141.9402 | 5.5 | 1.6968 / 55.5 | element 10 |
| 17 | -75.2679 | 0.2 | air |  |
| 18 | 62.4433 | 7.7 | 1.603 / 65.5 | element 11 |
| 19 | -64.231 | 2.3 | 1.84666 / 23.8 | element 12 |
| 20 | -1049.2013 | 0.1 | air |  |
| 21 | 64.3458 | 2.9 | 1.58913 / 61.2 | element 13 |
| 22 | 87.5547 | 7.093 | air |  |
| 23 | 264.147 | 2.5 | 1.7552 / 27.5 | element 14 |
| 24 | 61.286 | 3.3 | air |  |
| 25 | -74.2176 | 2.3 | 1.744 / 44.8 | element 15 |
| 26 | 36.8899 | 3.2 | 1.84666 / 23.8 | element 16 |
| 27 | -657.2884 | 4.1 | air |  |
| 28 | infinity | 29.0316 | air | stop |
| 29 | 24.0787 | 4 | 1.48749 / 70.5 | element 17 |
| 30 | 62.2885 | 5.2 | air |  |
| 31 | 53.5194 | 1.6 | 1.7552 / 27.5 | element 18 |
| 32 | 18.016 | 7.3 | 1.48749 / 70.5 | element 19 |
| 33 | -47.529 | 7.1 | air |  |
| 34 | -24.4743 | 1.4 | 1.795 / 45.3 | element 20 |
| 35 | 24.4905 | 6.1 | 1.7552 / 27.5 | element 21 |
| 36 | -49.8657 | 55.109587 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.6 | mm | 0.326 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 55 | mm | 0.22 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

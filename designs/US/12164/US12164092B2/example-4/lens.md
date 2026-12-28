# Telephoto lens, 22 elements, 105 mm, f/4.6

- lens: US12164092B2/example-4
- source: US12164092B2
- example: Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 105
- f_number: 4.6
- half_field_deg: 11.63
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and
method for manufacturing the zoom optical system". It has 22 elements with spherical surfaces only.
The focal length is 105 mm at f/4.6, with a half field of 11.63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.6827 | 7.892 | 1.6172 / 53.97 | element 1 |
| 2 | 394.9933 | 0.1 | air |  |
| 3 | 159.0936 | 2.7 | 1.65412 / 39.68 | element 2 |
| 4 | 63.4813 | 0.4 | air |  |
| 5 | 63.2835 | 13.01 | 1.43385 / 95.23 | element 3 |
| 6 | 2117.9666 | 1.133 | air |  |
| 7 | -497.9468 | 3.142 | 1.75211 / 25.05 | element 4 |
| 8 | -77.215 | 1.2 | 1.801 / 34.92 | element 5 |
| 9 | -1507.8397 | 2.012 | air |  |
| 10 | -227.5884 | 1.2 | 1.741 / 52.76 | element 6 |
| 11 | 44.1738 | 3.305 | 1.95 / 29.37 | element 7 |
| 12 | 88.158 | 3 | air |  |
| 13 | 856.2252 | 1.2 | 1.755 / 52.33 | element 8 |
| 14 | 154.4691 | 39.278 | air |  |
| 15 | 90.7956 | 4.667 | 1.49782 / 82.57 | element 9 |
| 16 | -91.3253 | 0.1 | air |  |
| 17 | 82.4837 | 4.664 | 1.5168 / 64.13 | element 10 |
| 18 | -91.7339 | 1.273 | 1.90265 / 35.77 | element 11 |
| 19 | 3838.7049 | 5.889 | air |  |
| 20 | infinity | 4.004 | air | stop |
| 21 | -38.3095 | 1.201 | 1.5927 / 35.31 | element 12 |
| 22 | 34.8427 | 3.809 | 1.78472 / 25.64 | element 13 |
| 23 | 248.9195 | 5.408 | air |  |
| 24 | -79.5459 | 2.986 | 1.95 / 29.37 | element 14 |
| 25 | -37.2045 | 0.1 | air |  |
| 26 | 132.6307 | 5.482 | 1.48749 / 70.32 | element 15 |
| 27 | -29.3373 | 1.2 | 1.84666 / 23.88 | element 16 |
| 28 | -127.7351 | 0.1 | air |  |
| 29 | 76.9312 | 2.621 | 1.801 / 34.92 | element 17 |
| 30 | -4278.2232 | 18.534 | air |  |
| 31 | 53.5368 | 1.2 | 1.90265 / 35.77 | element 18 |
| 32 | 27.4706 | 3.171 | air |  |
| 33 | -253.7258 | 2.603 | 1.71736 / 29.52 | element 19 |
| 34 | -46.3667 | 6.127 | air |  |
| 35 | -48.6736 | 1.2 | 1.72916 / 54.09 | element 20 |
| 36 | 65.5991 | 0.1 | air |  |
| 37 | 41.6441 | 3.079 | 1.71736 / 29.52 | element 21 |
| 38 | 294.9036 | 5.455 | air |  |
| 39 | 236.229 | 1.2 | 2.00272 / 19.32 | element 22 |
| 40 | 166.7882 | 54.014 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 105 | mm | 0.42 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 54.01 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 11.63 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

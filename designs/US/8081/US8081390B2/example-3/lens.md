# Zoom lens, 17 elements, 82.4 to 388 mm, f/4.6 to 5.7

- lens: US8081390B2/example-3
- source: US8081390B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.4 to 388
- f_number: 4.6 to 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus provided with the variable magnification optical system and method for manufacturing
variable magnification optical system". It has 17 elements with spherical surfaces only. The focal
length is 82.4 to 388 mm at f/4.6 to 5.7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 19 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d21 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 82.4 | 4.6 | not given | 3.2 | 21.21 | 3.98 | 40.26 | 28.3 | 41.006255 |
| 2 | 200 | 5.2 | not given | 43.26 | 11.6 | 13.6 | 29.88 | 18.33 | 61.3359 |
| 3 | 388 | 5.7 | not given | 61.37 | 1.4 | 23.79 | 31.96 | 3.92 | 73.660635 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.6056 | 3.6 | 1.80518 / 25.4 | element 1 |
| 2 | 106.6724 | 9.5 | 1.49782 / 82.6 | element 2 |
| 3 | -236.0925 | 0.2 | air |  |
| 4 | 79.8692 | 7.7 | 1.49782 / 82.6 | element 3 |
| 5 | 216.1842 | d5 | air |  |
| 6 | 1245.4086 | 3.8 | 1.80518 / 25.4 | element 4 |
| 7 | -62.3722 | 1.8 | 1.8061 / 40.9 | element 5 |
| 8 | 44.6712 | 4 | air |  |
| 9 | 73.9833 | 1.7 | 1.64 / 60.1 | element 6 |
| 10 | 26.4127 | 6 | 1.80384 / 33.9 | element 7 |
| 11 | 95.27 | 5.2 | air |  |
| 12 | -49.4813 | 2 | 1.795 / 45.3 | element 8 |
| 13 | 802.0738 | d13 | air |  |
| 14 | 70.7118 | 5.5 | 1.64 / 60.1 | element 9 |
| 15 | -68.7799 | 0.2 | air |  |
| 16 | 48.6749 | 5.2 | 1.49782 / 82.6 | element 10 |
| 17 | -122.491 | 2 | 1.7725 / 49.6 | element 11 |
| 18 | 77.7615 | 2.5 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | -31.8964 | 2.5 | 1.62041 / 60.3 | element 12 |
| 21 | -41.3589 | d21 | air |  |
| 22 | 151.6384 | 5.1 | 1.48749 / 70.5 | element 13 |
| 23 | -28.9806 | 1.5 | 1.80518 / 25.4 | element 14 |
| 24 | -49.5568 | 0.2 | air |  |
| 25 | 57.3841 | 2.9 | 1.48749 / 70.5 | element 15 |
| 26 | -762.4247 | d26 | air |  |
| 27 | -119.3028 | 1.4 | 1.795 / 45.3 | element 16 |
| 28 | 23.0311 | 4 | 1.80518 / 25.4 | element 17 |
| 29 | 68.7798 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.4 | mm | 0.33 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41 | mm | 0.164 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.36 | mm | 0.245 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 388 | mm | 1.55 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.69 | mm | 0.295 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.

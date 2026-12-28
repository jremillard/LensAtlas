# Wide-angle lens, 6 elements, 1.384 mm, f/1.8

- lens: US11714261B2/embodiment-1
- source: US11714261B2
- example: Embodiment 1, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.384
- f_number: 1.8
- half_field_deg: 91
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 6 elements with spherical surfaces only. The focal length is 1.384 mm at f/1.8, with a half
field of 91 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 91 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.48625 | 0.6 | 1.883 / 40.81 | element 1 |
| 2 | 2.713992 | 1.442879 | air |  |
| 3 | 11.70557 | 0.6 | 1.883 / 40.81 | element 2 |
| 4 | 2.01507 | 0.6912774 | air |  |
| 5 | 11.30402 | 1.687583 | 1.808 / 22.76 | element 3 |
| 6 | -6.196195 | 1.615263 | air |  |
| 7 | infinity | 0.2990324 | air | stop |
| 8 | 43.71384 | 1.625756 | 1.729 / 54.68 | element 4 |
| 9 | -3.851993 | 0.04966387 | air |  |
| 10 | 4.566245 | 1.948209 | 1.595 / 67.74 | element 5 |
| 11 | -2.4544 | 0.4984958 | 1.946 / 17.98 | element 6 |
| 12 | -7.904159 | 0.1 | air |  |
| 13 | infinity | 0.71 | 1.517 / 64.17 |  |
| 14 | infinity | 2.35926 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.384 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.633 | mm | 0.0371 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.82665 | mm | 0.0226 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.1365 | mm | 0.0411 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.909725 | mm | 0.0393 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.984247 | mm | 0.0239 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.900626 | mm | 0.0312 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 3.169 | mm | 0.0127 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element1` (calculated -4.15789): printed −4.633 does not follow from the
  printed radii, thickness and index (−4.158), though total f = 1.384 does.
- **Doubtful value** `f_element6` (calculated -3.9381): printed value of the 1.946 glass element
  corresponds to an index near 1.955.

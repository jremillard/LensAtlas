# Zoom lens, 8 elements, 6.417 to 18.473 mm, f/2.98 to 5.97

- lens: US8203799B2/example-8
- source: US8203799B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.417 to 18.473
- f_number: 2.98 to 5.97
- half_field_deg: 34.8 to 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 8 elements and 7 aspheric surfaces.
The focal length is 6.417 to 18.473 mm at f/2.98 to 5.97, with a half field of 34.8 to 12.6 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.41661 | 2.9791 | 34.8 | 8.28392 | 1.2 | 0.6 | 3.85489 |
| 2 | 10.74094 | 4.1204 | 21.3 | 3.70662 | 3.76658 | 2.99906 | 2.6123 |
| 3 | 18.47266 | 5.97 | 12.6 | 0.3 | 6.6353 | 5.53816 | 1.25861 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.4558 | 0.7 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 11.2219 | 0.4 | 1.63387 / 23.38 | element 2, asphere |
| 3 | 23.977 | 0.6 | 1.53071 / 55.69 | element 3 |
| 4 | 33.0045 | d4 | air | asphere |
| 5 | 6.286 | 1.7 | 1.85135 / 40.1 | element 4, asphere |
| 6 | -36.2083 | 0.3 | air | asphere |
| 7 | infinity | 0.2 | air | stop |
| 8 | 5.3791 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 19.3338 | 0.1 | 1.63387 / 23.38 | element 6 |
| 10 | 2.9288 | d10 | air | asphere |
| 11 | -32.2264 | 0.7 | 1.53071 / 55.69 | element 7 |
| 12 | 18.6991 | d12 | air |  |
| 13 | 17.6682 | 2.8 | 1.7432 / 49.34 | element 8 |
| 14 | -12.9541 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.50083 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 9.6773E-04 | -8.1145E-07 | -7.0577E-08 |
| 2 | 0 | -4.3088E-04 | 0 | 0 |
| 4 | 0 | 6.9286E-04 | 1.9123E-05 | 8.5575E-08 |
| 5 | 0 | -3.238E-03 | -3.2052E-04 | -5.8883E-06 |
| 6 | 0 | -5.5496E-03 | -1.2888E-05 | 3.067E-06 |
| 10 | 0 | 5.9801E-03 | -6.1655E-04 | 0 |
| 14 | 0 | -5.4142E-04 | 1.0651E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.41661 | mm | 0.0257 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50083 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.8 deg, position 1 | 3.82 | mm | 0.0764 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 10.74094 | mm | 0.043 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51071 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.3 deg, position 2 | 3.82 | mm | 0.0764 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 18.47266 | mm | 0.0739 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6666 | mm | 0.00924 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.6 deg, position 3 | 3.82 | mm | 0.0764 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

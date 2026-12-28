# Camera lens, 15 elements, 40.8 mm, f/2.88

- lens: US9261682B2/example-7
- source: US9261682B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40.8
- f_number: 2.88
- half_field_deg: 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Zoom lens". It has 15 elements and 5 aspheric
surfaces. The focal length is 40.8 mm at f/2.88, with a half field of 14.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.4893 | 6.86 | 1.48749 / 70.23 | element 1 |
| 2 | 565.7563 | 0.15 | air |  |
| 3 | 49.6451 | 2 | 1.90366 / 31.32 | element 2 |
| 4 | 35.4454 | 1.84 | air |  |
| 5 | 35.6044 | 10.25 | 1.43875 / 94.93 | element 3 |
| 6 | 1710.8247 | 1 | air |  |
| 7 | 120.4454 | 5.55 | 1.91082 / 35.25 | element 4 |
| 8 | -44.7712 | 1.6 | 1.734 / 51.47 | element 5 |
| 9 | 21.0744 | 3.07 | 1.92286 / 20.88 | element 6 |
| 10 | 29.6069 | 4.91 | air |  |
| 11 | -36.2415 | 1.5 | 1.834 / 37.16 | element 7 |
| 12 | 86.6417 | 38.494 | air |  |
| 13 | infinity | 1.25 | air | stop |
| 14 | 27.7712 | 4.35 | 1.744 / 44.78 | element 8 |
| 15 | 223.0077 | 1.1 | air |  |
| 16 | 22.9349 | 3.89 | 1.43875 / 94.93 | element 9 |
| 17 | 57.3117 | 1.4 | 1.90366 / 31.32 | element 10 |
| 18 | 17.2397 | 4.25 | 1.497 / 81.54 | element 11 |
| 19 | 62.1173 | 0.15 | air |  |
| 20 | 20.4824 | 4.28 | 1.59201 / 67.02 | element 12, asphere |
| 21 | -106.2208 | 1.826 | air | asphere |
| 22 | -125.2693 | 1.2 | 1.72903 / 54.04 | element 13, asphere |
| 23 | 16.2033 | 6.757 | air | asphere |
| 24 | 87.2011 | 1.2 | 1.78472 / 25.68 | element 14 |
| 25 | 41.6649 | 4.804 | air |  |
| 26 | 77.937 | 4.43 | 1.834 / 37.16 | element 15 |
| 27 | -42.7999 | 30.335 | air | asphere |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 1.2982 | -3.2411E-05 | -4.4282E-08 | -8.3773E-10 | 5.0168E-12 |
| 21 | 0 | 2.4624E-05 | 6.0342E-08 | -7.2514E-10 | 9.1331E-12 |
| 22 | 0 | -3.2217E-05 | 9.1917E-07 | -1.2951E-08 | 7.1111E-11 |
| 23 | -1.6218 | -2.7136E-06 | 1.0068E-06 | -1.6727E-08 | 1.0766E-10 |
| 27 | 1.0102 | -7.9365E-07 | -1.8224E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.8 | mm | 0.163 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 33.77 | mm | 0.135 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.9 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

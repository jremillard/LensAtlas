# Zoom lens, 21 elements, 123.5 to 592.46 mm, f/4.9 to 6.5

- lens: US11953662B2/example-11
- source: US11953662B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 123.5 to 592.46
- f_number: 4.9 to 6.5
- half_field_deg: 9.7 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens, lens barrel, and image-capturing
device". It has 21 elements with spherical surfaces only. The focal length is 123.5 to 592.46 mm at
f/4.9 to 6.5, with a half field of 9.7 to 2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d18 | d28 | d33 | d38 | d40 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 123.5 | 4.9 | 9.7 | 30.404 | 33.465 | 30.133 | 14.688 | 54.774 | 1.006183 |
| 2 | 250 | 5.7 | 4.8 | 89.736 | 28.444 | 16.798 | 8.887 | 78.931 | 1.005963 |
| 3 | 592.46 | 6.5 | 2 | 125.249 | 3.5 | 22.956 | 1.998 | 104.606 | 1.005944 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 256.694 | 3 | 1.8061 / 40.7 | element 1 |
| 2 | 125.679 | 11.8 | 1.437 / 95.1 | element 2 |
| 3 | -4747.869 | 0.15 | air |  |
| 4 | 129.531 | 9.8 | 1.497 / 81.6 | element 3 |
| 5 | -11397.768 | d5 | air |  |
| 6 | 38.561 | 2 | 1.74 / 28.3 | element 4 |
| 7 | 34.469 | 18.253 | air |  |
| 8 | -196.027 | 1 | 1.804 / 46.5 | element 5 |
| 9 | 57.373 | 2 | air |  |
| 10 | 58.556 | 3 | 1.85478 / 24.8 | element 6 |
| 11 | 143.549 | 6.092 | air |  |
| 12 | 114.81 | 5 | 1.51823 / 59 | element 7 |
| 13 | -108.788 | 2.5 | air |  |
| 14 | -200.219 | 1.5 | 1.6968 / 55.5 | element 8 |
| 15 | 200.501 | 11.683 | air |  |
| 16 | -118.932 | 1.5 | 1.734 / 51.5 | element 9 |
| 17 | 50.246 | 2.933 | 1.85 / 27 | element 10 |
| 18 | 139.434 | d18 | air |  |
| 19 | 311.008 | 3.873 | 1.673 / 38.2 | element 11 |
| 20 | -123.779 | 0.15 | air |  |
| 21 | 81.967 | 5 | 1.497 / 81.6 | element 12 |
| 22 | -61.169 | 1 | 1.95375 / 32.3 | element 13 |
| 23 | -227.665 | 0.15 | air |  |
| 24 | 38.264 | 4.206 | 1.6134 / 44.3 | element 14 |
| 25 | 86.675 | 2.455 | air |  |
| 26 | 59.317 | 1 | 1.72151 / 29.2 | element 15 |
| 27 | 34.907 | 5.761 | air |  |
| 28 | infinity | d28 | air | stop |
| 29 | 75.972 | 1 | 2.0509 / 26.9 | element 16 |
| 30 | 38.297 | 4.15 | 1.51742 / 52.4 | element 17 |
| 31 | -107.567 | 0.15 | air |  |
| 32 | 55.288 | 3.57 | 1.697 / 48.5 | element 18 |
| 33 | 707.173 | d33 | air |  |
| 34 | 86.247 | 2 | 1.85478 / 24.8 | element 19 |
| 35 | -238.208 | 1 | 1.72916 / 54.1 | element 20 |
| 36 | 30.459 | 8.33 | air |  |
| 37 | -76.981 | 1 | 1.72916 / 54.1 | element 21 |
| 38 | -2401.229 | d38 | air |  |
| 39 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 40 | infinity | d40 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 123.5 | mm | 0.494 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 250 | mm | 1 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 592.46 | mm | 2.37 | printed | lens table of Example 11 in text.md |
| ih | image height of the chief ray, magnitude | 9.7 deg | 21.64 | mm | 0.433 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected misprint:** the radius of surface 3 is -4747.869, not 4747.869; the minus sign is
  missing in the patent. With the minus sign the first lens group has 240.26 mm and the whole lens
  250.0 and 592.5 mm at positions 2 and 3, as printed. As printed they are 251.3, 255.6 and 863.8.
  The paraxial focus now stays at one place (1.006 mm behind the last surface at all three
  positions; as printed 3.8, 12.6 and 93.9 mm). The light spot at the long end shrinks from 440 to 4
  micrometers. No other single change does this.

# Zoom lens, 11 elements, 38.8 to 110.5 mm, f/4.2 to 8.2

- lens: US5499141A/example-6
- source: US5499141A
- example: Example 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.8 to 110.5
- f_number: 4.2 to 8.2
- half_field_deg: 29.1 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 38.8 to 110.5 mm at f/4.2 to 8.2, with a half field of 29.1 to
10.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8 | 4.2 | 29.1 | 1.9829 | 3.1351 | 3.7777 | 14.9653 | 10.457121 |
| 2 | 110.5 | 8.2 | 10.8 | 15.169 | 5.6468 | 1.2661 | 1.7792 | 51.468701 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.4996 | 1.633 | 1.80518 / 25.35 | element 1 |
| 2 | 20.0124 | 0.628 | air |  |
| 3 | 19.8728 | 3.893 | 1.6228 / 57.03 | element 2 |
| 4 | -287.9579 | d4 | air |  |
| 5 | -40.3757 | 1.256 | 1.77279 / 49.45 | element 3 |
| 6 | 16.5217 | 1.005 | air |  |
| 7 | 16.5098 | 2.135 | 1.7552 / 27.61 | element 4 |
| 8 | -106.6373 | d8 | air |  |
| 9 | -22.7367 | 1.256 | 1.77279 / 49.45 | element 5 |
| 10 | -2175.3454 | d10 | air |  |
| 11 | infinity | 1.884 | air | stop |
| 12 | 66.0846 | 2.009 | 1.62041 / 60.14 | element 6 |
| 13 | -27.267 | 0.126 | air |  |
| 14 | 45.6746 | 3.391 | 1.5186 / 69.98 | element 7 |
| 15 | -11.8063 | 1.507 | 1.80518 / 25.35 | element 8 |
| 16 | -22.9676 | d16 | air |  |
| 17 | -71.1985 | 2.888 | 1.80518 / 25.35 | element 9 |
| 18 | -22.6322 | 0.628 | air |  |
| 19 | -42.6267 | 1.507 | 1.84042 / 43.35 | element 10 |
| 20 | -147.0292 | 4.144 | air |  |
| 21 | -14.5779 | 1.507 | 1.77279 / 49.45 | element 11 |
| 22 | -212.5809 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8 | mm | 0.155 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.4579 | mm | 0.0418 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 110.5 | mm | 0.442 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.4709 | mm | 0.206 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Zoom lens, 11 elements, 38.8 to 110.5 mm, f/4.1 to 8.2

- lens: US5499141A/example-5
- source: US5499141A
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.8 to 110.5
- f_number: 4.1 to 8.2
- half_field_deg: 28.9 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 38.8 to 110.5 mm at f/4.1 to 8.2, with a half field of 28.9 to
10.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8 | 4.1 | 28.9 | 1.9829 | 3.763 | 4.1545 | 14.9653 | 10.014459 |
| 2 | 110.5 | 8.2 | 10.7 | 15.169 | 6.2747 | 1.6429 | 1.7792 | 51.854562 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.7385 | 1.633 | 1.80518 / 25.35 | element 1 |
| 2 | 21.3035 | 0.628 | air |  |
| 3 | 21.0319 | 3.893 | 1.6228 / 57.03 | element 2 |
| 4 | -341.0792 | d4 | air |  |
| 5 | -51.9442 | 1.256 | 1.77279 / 49.45 | element 3 |
| 6 | 17.0448 | 2.888 | 1.7552 / 27.61 | element 4 |
| 7 | -133.8779 | d7 | air |  |
| 8 | -19.9515 | 1.256 | 1.77279 / 49.45 | element 5 |
| 9 | -151.1844 | d9 | air |  |
| 10 | infinity | 1.884 | air | stop |
| 11 | 89.4983 | 2.009 | 1.62041 / 60.14 | element 6 |
| 12 | -28.8833 | 0.126 | air |  |
| 13 | 44.5675 | 3.391 | 1.5186 / 69.98 | element 7 |
| 14 | -11.5129 | 1.507 | 1.80518 / 25.35 | element 8 |
| 15 | -20.3434 | d15 | air |  |
| 16 | -54.3667 | 3.14 | 1.80518 / 25.35 | element 9 |
| 17 | -21.7045 | 0.628 | air |  |
| 18 | -48.6549 | 1.507 | 1.84042 / 43.35 | element 10 |
| 19 | -141.6808 | 4.144 | air |  |
| 20 | -14.7784 | 1.507 | 1.77279 / 49.45 | element 11 |
| 21 | -280.6453 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8 | mm | 0.155 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.0151 | mm | 0.0401 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 110.5 | mm | 0.442 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.856 | mm | 0.207 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Zoom lens, 11 elements, 39.2 to 111.7 mm, f/4.1 to 8.2

- lens: US5499141A/example-1
- source: US5499141A
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 111.7
- f_number: 4.1 to 8.2
- half_field_deg: 28.9 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 39.2 to 111.7 mm at f/4.1 to 8.2, with a half field of 28.9 to
10.7 degrees. The table gives 3 positions.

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
| 1 | 39.2 | 4.1 | 28.9 | 2.0053 | 3.8056 | 4.2014 | 15.1344 | 10.128168 |
| 2 | 81.1 | 6.8 | 14.5 | 11.543 | 5.0756 | 2.9314 | 4.8474 | 37.209634 |
| 3 | 111.7 | 8.2 | 10.7 | 15.3403 | 6.3456 | 1.6614 | 1.7994 | 52.445856 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.1761 | 1.651 | 1.80518 / 25.35 | element 1 |
| 2 | 21.5442 | 0.635 | air |  |
| 3 | 21.2695 | 3.937 | 1.6228 / 57.03 | element 2 |
| 4 | -344.9316 | d4 | air |  |
| 5 | -52.531 | 1.27 | 1.77279 / 49.45 | element 3 |
| 6 | 17.2373 | 2.921 | 1.7552 / 27.61 | element 4 |
| 7 | -135.3903 | d7 | air |  |
| 8 | -20.1769 | 1.27 | 1.77279 / 49.45 | element 5 |
| 9 | -152.8922 | d9 | air |  |
| 10 | infinity | 1.905 | air | stop |
| 11 | 90.5093 | 2.032 | 1.62041 / 60.14 | element 6 |
| 12 | -29.2096 | 0.127 | air |  |
| 13 | 45.0709 | 3.429 | 1.5186 / 69.98 | element 7 |
| 14 | -11.643 | 1.524 | 1.80518 / 25.35 | element 8 |
| 15 | -20.5732 | d15 | air |  |
| 16 | -54.9808 | 3.175 | 1.80518 / 25.35 | element 9 |
| 17 | -21.9497 | 0.635 | air |  |
| 18 | -49.2045 | 1.524 | 1.84042 / 43.35 | element 10 |
| 19 | -143.2813 | 4.191 | air |  |
| 20 | -14.9454 | 1.524 | 1.77279 / 49.45 | element 11 |
| 21 | -283.9813 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.1281 | mm | 0.0405 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 81.1 | mm | 0.324 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.2092 | mm | 0.149 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 111.7 | mm | 0.447 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.4451 | mm | 0.21 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

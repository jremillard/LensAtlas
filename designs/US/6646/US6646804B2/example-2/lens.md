# Zoom lens, 22 elements, 72.5 to 195 mm, f/2.9

- lens: US6646804B2/example-2
- source: US6646804B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.5 to 195
- f_number: 2.9
- half_field_deg: 17.1 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and optical apparatus using
the same". It has 22 elements with spherical surfaces only. The focal length is 72.5 to 195 mm at
f/2.9, with a half field of 17.1 to 6.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 | d19 | d25 | d43 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.5 | 2.9 | 17.1 | 8.93 | 0.15 | 29.97 | 4.3 | 56.289321 |
| 2 | 99.5 | 2.9 | not given | 9.27 | 10.75 | 23.17 | 0.15 | 56.295289 |
| 3 | 195 | 2.9 | 6.2 | 11.58 | 23.45 | 0.15 | 8.16 | 56.291447 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 356.432 | 2.8 | 1.801 / 35 | element 1 |
| 2 | 105.963 | 0.51 | air |  |
| 3 | 115.226 | 5.09 | 1.48749 / 70.2 | element 2 |
| 4 | 324.799 | 0.15 | air |  |
| 5 | 121.032 | 7.19 | 1.48749 / 70.2 | element 3 |
| 6 | -1610.69 | 0.15 | air |  |
| 7 | 75.548 | 7.13 | 1.48749 / 70.2 | element 4 |
| 8 | 210.911 | d8 | air |  |
| 9 | 57.175 | 3 | 1.7847 / 26.3 | element 5 |
| 10 | 45.651 | 1.45 | air |  |
| 11 | 51.733 | 9.75 | 1.48749 / 70.2 | element 6 |
| 12 | 1094.956 | d12 | air |  |
| 13 | 212.158 | 1.4 | 1.83481 / 42.7 | element 7 |
| 14 | 30.453 | 7.08 | air |  |
| 15 | -79.314 | 1.4 | 1.51633 / 64.1 | element 8 |
| 16 | 35.144 | 6.61 | 1.84666 / 23.8 | element 9 |
| 17 | -4959.33 | 3.19 | air |  |
| 18 | -46.447 | 1.4 | 1.7725 / 49.6 | element 10 |
| 19 | -281.544 | d19 | air |  |
| 20 | -696.658 | 6.95 | 1.497 / 81.5 | element 11 |
| 21 | -30.928 | 0.5 | air |  |
| 22 | -30.664 | 1.45 | 1.8044 / 39.6 | element 12 |
| 23 | -51.445 | 0.15 | air |  |
| 24 | 142.742 | 3.22 | 1.83481 / 42.7 | element 13 |
| 25 | -424.715 | d25 | air |  |
| 26 | infinity | 0.3 | air | stop |
| 27 | 39.801 | 6 | 1.7725 / 49.6 | element 14 |
| 28 | 72.709 | 11.28 | air |  |
| 29 | 56.87 | 2 | 1.7847 / 26.3 | element 15 |
| 30 | 22.764 | 0.15 | air |  |
| 31 | 23.291 | 6.5 | 1.51633 / 64.1 | element 16 |
| 32 | -138.022 | 3.5 | air |  |
| 33 | -687.332 | 3.16 | 1.84666 / 23.8 | element 17 |
| 34 | -51.923 | 1 | 1.66755 / 41.9 | element 18 |
| 35 | 52.1 | 2.25 | air |  |
| 36 | -182.246 | 1.5 | 1.56873 / 63.2 | element 19 |
| 37 | 46.916 | 4.81 | air |  |
| 38 | 65.955 | 11.5 | 1.497 / 81.5 | element 20 |
| 39 | -23.351 | 0.15 | air |  |
| 40 | -23.857 | 2 | 1.874 / 35.3 | element 21 |
| 41 | -55.118 | 3.99 | air |  |
| 42 | 66.661 | 5 | 1.80518 / 25.4 | element 22 |
| 43 | 217.647 | d43 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.5 | mm | 0.29 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 99.5 | mm | 0.398 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

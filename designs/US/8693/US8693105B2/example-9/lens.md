# Zoom projection lens, 18 elements, 10 to 16.4 mm, f/2.48

- lens: US8693105B2/example-9
- source: US8693105B2
- example: Example 9, in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 16.4
- f_number: 2.48
- half_field_deg: 27.6 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujifilm Corporation from the patent "Variable magnification optical
system for projection and projection-type display apparatus". It has 18 elements with spherical
surfaces only. The focal length is 10 to 16.4 mm at f/2.48, with a half field of 27.6 to 17.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d15 | d21 | d39 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.48 | 27.6 | 27.2754 | 4.6531 | 1.0354 | 0.00289 |
| 2 | 12.81 | 2.48 | not given | 18.8919 | 1.0172 | 13.0547 | 0.004692 |
| 3 | 16.4 | 2.48 | 17.5 | 6.9006 | 0.2606 | 25.8026 | 0.004986 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.9299 | 3.2958 | 1.51633 / 64.14 | element 1 |
| 2 | -1272.8642 | 0.1295 | air |  |
| 3 | 32.6029 | 1.0878 | 1.713 / 53.87 | element 2 |
| 4 | 16.0461 | 4.7192 | air |  |
| 5 | -65.7812 | 0.9324 | 1.618 / 63.33 | element 3 |
| 6 | 17.4318 | 3.7953 | air |  |
| 7 | -47.5579 | 0.7252 | 1.8061 / 40.92 | element 4 |
| 8 | 78.198 | 1.322 | air |  |
| 9 | 43.2564 | 0.7915 | 1.76182 / 26.52 | element 5 |
| 10 | 20.2171 | 5.7093 | 1.8061 / 40.92 | element 6 |
| 11 | -31.5136 | d11 | air |  |
| 12 | -14.4923 | 0.8029 | 1.713 / 53.87 | element 7 |
| 13 | -111.5868 | 1.119 | air |  |
| 14 | -45.4442 | 3.791 | 1.57501 / 41.5 | element 8 |
| 15 | -15.3715 | d15 | air |  |
| 16 | -131.8496 | 3.8114 | 1.497 / 81.54 | element 9 |
| 17 | -19.662 | 0.1294 | air |  |
| 18 | -21.5083 | 0.8728 | 1.7552 / 27.51 | element 10 |
| 19 | -45.089 | 0.1295 | air |  |
| 20 | 54.5055 | 2.3731 | 1.618 / 63.33 | element 11 |
| 21 | -66.3736 | d21 | air |  |
| 22 | -42.362 | 0.518 | 1.48749 / 70.23 | element 12 |
| 23 | 21.7869 | 1 | air |  |
| 24 | infinity | 6.8288 | air | stop |
| 25 | 41.5083 | 1.6191 | 1.8061 / 33.27 | element 13 |
| 26 | -62.9566 | 16.6479 | air |  |
| 27 | 27.1678 | 0.518 | 1.713 / 53.87 | element 14 |
| 28 | 17.4161 | 0.9496 | air |  |
| 29 | 37.2278 | 2.9872 | 1.497 / 81.54 | element 15 |
| 30 | -17.4902 | 1.0544 | air |  |
| 31 | -15.4182 | 0.5076 | 1.834 / 37.16 | element 16 |
| 32 | 28.143 | 0.1875 | air |  |
| 33 | 33.7712 | 2.868 | 1.497 / 81.54 | element 17 |
| 34 | -29.0679 | 0.0777 | air |  |
| 35 | 30.6653 | 3.9897 | 1.497 / 81.54 | element 18 |
| 36 | -18.8389 | 5.6778 | air |  |
| 37 | infinity | 30.172 | 1.51633 / 64.14 |  |
| 38 | infinity | 0.777 | 1.50847 / 61.19 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 12.81 | mm | 0.0512 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 16.4 | mm | 0.0656 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Thickness 26 is printed as 16.8479. US8976455B2, table 15, prints the same lens with 16.6479, and
  only that gives 10.00 mm and an image that stays in place. 16.6479 is used here.

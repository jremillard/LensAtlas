# Zoom lens, 21 elements, 82.4 to 194 mm, f/4

- lens: US5920435A/table-1
- source: US5920435A
- example: Table 1, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.4 to 194
- f_number: 4
- half_field_deg: 14.4 to 6.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 21 elements with spherical
surfaces only. The focal length is 82.4 to 194 mm at f/4, with a half field of 14.4 to 6.15 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d19 | d24 | d39 |
|---|---|---|---|---|---|---|
| 1 | 82.4 | 4 | 14.4 | 3.3315 | 42.4152 | 50.018746 |
| 2 | 105 | 4 | 11.25 | 14.1165 | 32.313 | 49.335719 |
| 3 | 194 | 4 | 6.15 | 22.4546 | 3.8086 | 69.50062 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.5689 | 2.5 | 1.86074 / 23.01 | element 1 |
| 2 | 54.6088 | 4.4623 | air |  |
| 3 | 125.2484 | 8.1078 | 1.80458 / 25.5 | element 2 |
| 4 | -114.3868 | 1.4036 | air |  |
| 5 | -717.9812 | 1.8 | 1.67025 / 57.53 | element 3 |
| 6 | 64.8899 | 11.9531 | air |  |
| 7 | -48.2282 | 1.8 | 1.713 / 53.93 | element 4 |
| 8 | -181.7976 | 0.1 | air |  |
| 9 | 132.436 | 4.4439 | 1.72 / 50.19 | element 5 |
| 10 | 959.6726 | 2 | air |  |
| 11 | 225.8299 | 6.6705 | 1.80411 / 46.54 | element 6 |
| 12 | -142.4932 | 0.1 | air |  |
| 13 | 194.7697 | 1.8 | 1.86074 / 23.01 | element 7 |
| 14 | 65.8071 | 8.4092 | 1.49782 / 82.52 | element 8 |
| 15 | -855.2567 | 0.1 | air |  |
| 16 | 64.2082 | 7.0404 | 1.49782 / 82.52 | element 9 |
| 17 | 355.4772 | 0.1 | air |  |
| 18 | 108.6708 | 4.4253 | 1.49782 / 82.52 | element 10 |
| 19 | 406.2827 | d19 | air |  |
| 20 | -182.2134 | 1.8 | 1.80218 / 44.69 | element 11 |
| 21 | 34.7719 | 6.3571 | 1.86074 / 23.01 | element 12 |
| 22 | 133.7423 | 2.8713 | air |  |
| 23 | -137.7067 | 1.8 | 1.80411 / 46.54 | element 13 |
| 24 | 99.1954 | d24 | air |  |
| 25 | infinity | 1 | air | stop |
| 26 | 119.4745 | 5.2877 | 1.67003 / 47.07 | element 14 |
| 27 | -127.0264 | 0.1 | air |  |
| 28 | 54.4238 | 8.8922 | 1.48749 / 70.41 | element 15 |
| 29 | -71.273 | 1.8 | 1.86074 / 23.01 | element 16 |
| 30 | 293.7445 | 0.1 | air |  |
| 31 | 30.8625 | 9.4426 | 1.5168 / 64.1 | element 17 |
| 32 | 698.04 | 0.1 | air |  |
| 33 | 29.5818 | 1.8 | 1.80411 / 46.54 | element 18 |
| 34 | 22.8055 | 16.6395 | air |  |
| 35 | 332.0543 | 3.7213 | 1.86074 / 23.01 | element 19 |
| 36 | -65.3245 | 2.664 | air |  |
| 37 | -28.3332 | 1.8 | 1.80411 / 46.54 | element 20 |
| 38 | 28.8409 | 5.8422 | 1.59507 / 35.51 | element 21 |
| 39 | -168.7423 | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.4 | mm | 0.33 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

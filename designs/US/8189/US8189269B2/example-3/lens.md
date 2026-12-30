# Zoom lens, 17 elements, 206 to 485 mm, f/3.92 to 5.92

- lens: US8189269B2/example-3
- source: US8189269B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 206 to 485
- f_number: 3.92 to 5.92
- half_field_deg: 5.92 to 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus equipped
therewith and method for manufacturing the zoom optical system". It has 17 elements with spherical
surfaces only. The focal length is 206 to 485 mm at f/3.92 to 5.92, with a half field of 5.92 to 2.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 206 | 3.92 | 5.92 | 69.017 | 38.601 | 2 | 26.981 | 47.013919 |
| 2 | 305 | 4.51 | 4 | 99.752 | 28.096 | 5.986 | 17.61 | 62.701208 |
| 3 | 485 | 5.92 | 2.5 | 124.91 | 0.4 | 48.891 | 2 | 63.197682 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.4295 | 2.2 | 1.882997 / 40.76 | element 1 |
| 2 | 118.8362 | 9.2593 | 1.49782 / 82.51 | element 2 |
| 3 | 736.0691 | 0.2 | air |  |
| 4 | 125.9346 | 10.4209 | 1.456 / 91.21 | element 3 |
| 5 | -2048.5213 | d5 | air |  |
| 6 | -271.5836 | 2 | 1.698947 / 30.13 | element 4 |
| 7 | -138.1248 | 4 | air |  |
| 8 | -635.5274 | 2.1397 | 1.59551 / 39.22 | element 5 |
| 9 | -134.8098 | 1.5 | 1.882997 / 40.76 | element 6 |
| 10 | 194.2742 | 5.2488 | air |  |
| 11 | -59.421 | 1.5 | 1.882997 / 40.76 | element 7 |
| 12 | 134.2058 | 4.0091 | 1.84666 / 23.78 | element 8 |
| 13 | -123.7939 | d13 | air |  |
| 14 | 119.9455 | 8 | 1.743997 / 44.79 | element 9 |
| 15 | -166.0361 | 1.1752 | air |  |
| 16 | 62.3217 | 6.071 | 1.717004 / 47.93 | element 10 |
| 17 | -263.5052 | 1.5018 | 1.90366 / 31.27 | element 11 |
| 18 | 59.7305 | 6.4358 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 138.8635 | 3.0034 | 1.658441 / 50.89 | element 12 |
| 21 | -385.4491 | 0.2 | air |  |
| 22 | 70.556 | 5.4227 | 1.5168 / 64.11 | element 13 |
| 23 | -101.2001 | 1.5 | 1.90366 / 31.27 | element 14 |
| 24 | -1083.1653 | d24 | air |  |
| 25 | 47.5908 | 1.6 | 1.882997 / 40.76 | element 15 |
| 26 | 29.1167 | 22.1429 | air |  |
| 27 | -141.7167 | 2.2825 | 1.7859 / 44.17 | element 16 |
| 28 | 27.8192 | 8 | 1.90366 / 31.27 | element 17 |
| 29 | 419.8714 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 206 | mm | 0.824 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 47.013 | mm | 0.188 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 305 | mm | 1.22 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.7 | mm | 0.251 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 485 | mm | 1.94 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.199 | mm | 0.253 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

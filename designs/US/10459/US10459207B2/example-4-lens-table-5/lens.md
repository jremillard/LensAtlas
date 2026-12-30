# Zoom lens, 18 elements, 103 to 388 mm, f/4.84 to 5.86

- lens: US10459207B2/example-4-lens-table-5
- source: US10459207B2
- example: Example 4 lens table 5, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 388
- f_number: 4.84 to 5.86
- half_field_deg: 11.7 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus, and
manufacturing method for the zooming optical system". It has 18 elements with spherical surfaces
only. The focal length is 103 to 388 mm at f/4.84 to 5.86, with a half field of 11.7 to 3.1 degrees.
The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.84 | 11.7 | 17.898 | 34.045 | 6.078 | 20.042 | 70.952038 |
| 2 | 200 | 5.3 | 6 | 41.055 | 20.108 | 21.988 | 8.963 | 80.054237 |
| 3 | 388 | 5.86 | 3.1 | 58.209 | 2 | 29.609 | 8.026 | 91.474649 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 257.902 | 2 | 1.90265 / 35.7 | element 1 |
| 2 | 97.659 | 11 | 1.49782 / 82.6 | element 2 |
| 3 | -314.68 | 0.1 | air |  |
| 4 | 79.13 | 10 | 1.49782 / 82.6 | element 3 |
| 5 | 2088.342 | d5 | air |  |
| 6 | 123.691 | 5.763 | 1.8061 / 33.3 | element 4 |
| 7 | -77.164 | 2 | 1.603 / 65.4 | element 5 |
| 8 | 69.162 | 5.674 | air |  |
| 9 | -187.746 | 2 | 1.83481 / 42.7 | element 6 |
| 10 | 35.095 | 4.37 | 1.84666 / 23.8 | element 7 |
| 11 | 112.202 | 6.514 | air |  |
| 12 | -44.561 | 1.8 | 1.83481 / 42.7 | element 8 |
| 13 | 581.099 | d13 | air |  |
| 14 | 97.574 | 4.25 | 1.62041 / 60.3 | element 9 |
| 15 | -88.827 | 0.1 | air |  |
| 16 | 84.452 | 2 | 1.90366 / 31.3 | element 10 |
| 17 | 32.485 | 5.655 | 1.62041 / 60.3 | element 11 |
| 18 | -240.662 | d18 | air |  |
| 19 | infinity | 3 | air | stop |
| 20 | -57.65 | 1.5 | 1.71999 / 50.3 | element 12 |
| 21 | 62.52 | 3.298 | 1.83481 / 42.7 | element 13 |
| 22 | -209.983 | d22 | air |  |
| 23 | 91.072 | 5 | 1.48749 / 70.3 | element 14 |
| 24 | -99.387 | 2.087 | air |  |
| 25 | 62.24 | 2 | 1.85026 / 32.4 | element 15 |
| 26 | 35.334 | 5.183 | 1.49782 / 82.6 | element 16 |
| 27 | 602.097 | 17.041 | air |  |
| 28 | 42.594 | 4.263 | 1.7552 / 27.6 | element 17 |
| 29 | -76.745 | 1.5 | 1.883 / 40.7 | element 18 |
| 30 | 33.248 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 4 lens table 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 71 | mm | 0.284 | printed | lens table of Example 4 lens table 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 11.7 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 4 lens table 5 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 4 lens table 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 80.1 | mm | 0.32 | printed | lens table of Example 4 lens table 5 in text.md |
| f_3 | focal length | position 3 | 388 | mm | 1.55 | printed | lens table of Example 4 lens table 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 91.5 | mm | 0.366 | printed | lens table of Example 4 lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

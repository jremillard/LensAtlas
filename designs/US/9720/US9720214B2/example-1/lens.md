# Zoom lens, 13 elements, 46.014 to 244.162 mm, f/4.5 to 5.8

- lens: US9720214B2/example-1
- source: US9720214B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.014 to 244.162
- f_number: 4.5 to 5.8
- half_field_deg: 13.23 to 2.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens system, imaging optical device, and
digital apparatus". It has 13 elements with spherical surfaces only. The focal length is 46.014 to
244.162 mm at f/4.5 to 5.8, with a half field of 13.23 to 2.54 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 46.014 | 4.501 | 13.227 | 1.8 | 22.229 | 27.095 | 25.436594 |
| 2 | 108.925 | 5.462 | 5.67 | 42.056 | 9.74 | 14.942 | 52.57481 |
| 3 | 244.162 | 5.803 | 2.536 | 74.858 | 2.19 | 1.989 | 62.585724 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.406 | 3.814 | 1.48749 / 70.44 | element 1 |
| 2 | 731.888 | 0.1 | air |  |
| 3 | 70.141 | 1 | 1.8061 / 33.27 | element 2 |
| 4 | 45.673 | 5.586 | 1.48749 / 70.44 | element 3 |
| 5 | 400.081 | d5 | air |  |
| 6 | 58.88 | 0.8 | 1.7725 / 49.62 | element 4 |
| 7 | 20.907 | 15.715 | air |  |
| 8 | 34.344 | 1.493 | 1.75211 / 25.05 | element 5 |
| 9 | 62.884 | d9 | air |  |
| 10 | infinity | 9.196 | air | stop |
| 11 | -81.467 | 0.8 | 1.6968 / 55.46 | element 6 |
| 12 | 30.322 | 0.874 | air |  |
| 13 | 28.762 | 3 | 1.75211 / 25.05 | element 7 |
| 14 | 58.867 | 9.43 | air |  |
| 15 | -815.151 | 2.024 | 1.48749 / 70.44 | element 8 |
| 16 | -43.773 | 2.521 | air |  |
| 17 | 146.621 | 0.7 | 1.75211 / 25.05 | element 9 |
| 18 | 26.929 | 4.01 | 1.51823 / 58.96 | element 10 |
| 19 | -48.488 | 0.4 | air |  |
| 20 | 31.674 | 3.055 | 1.497 / 81.61 | element 11 |
| 21 | -134.875 | d21 | air |  |
| 22 | 230.497 | 1.722 | 1.84666 / 23.78 | element 12 |
| 23 | -87.228 | 0.81 | 1.6968 / 55.46 | element 13 |
| 24 | 25.566 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.014 | mm | 0.184 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 25.441 | mm | 0.102 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 108.925 | mm | 0.436 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 244.162 | mm | 0.977 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

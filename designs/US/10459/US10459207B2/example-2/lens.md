# Zoom lens, 18 elements, 72 to 390 mm, f/4.54 to 5.88

- lens: US10459207B2/example-2
- source: US10459207B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 390
- f_number: 4.54 to 5.88
- half_field_deg: 16.85 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus, and
manufacturing method for the zooming optical system". It has 18 elements with spherical surfaces
only. The focal length is 72 to 390 mm at f/4.54 to 5.88, with a half field of 16.85 to 3.1 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72 | 4.54 | 16.85 | 2 | 28.7 | 15.94 | 29.04 | 30.005 | 55.725847 |
| 2 | 200 | 5.44 | 6 | 47.946 | 17.52 | 29.759 | 8.875 | 22.265 | 80.989559 |
| 3 | 390 | 5.88 | 3.1 | 67 | 3 | 42.88 | 2 | 23.642 | 87.888975 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.093 | 1.8 | 1.883 / 40.7 | element 1 |
| 2 | 94.341 | 10.098 | 1.49782 / 82.6 | element 2 |
| 3 | -579.376 | 0.1 | air |  |
| 4 | 90.32 | 9.392 | 1.49782 / 82.6 | element 3 |
| 5 | -1839.35 | d5 | air |  |
| 6 | -1407.394 | 4.344 | 1.80518 / 25.5 | element 4 |
| 7 | -80.39 | 2 | 1.59319 / 67.9 | element 5 |
| 8 | 128.565 | 4.528 | air |  |
| 9 | -287.557 | 1.9 | 1.83481 / 42.7 | element 6 |
| 10 | 40.64 | 3.951 | 1.84666 / 23.8 | element 7 |
| 11 | 116.253 | 5.759 | air |  |
| 12 | -69.042 | 1.8 | 1.83481 / 42.7 | element 8 |
| 13 | 177.936 | d13 | air |  |
| 14 | 102.836 | 4.827 | 1.64 / 60.2 | element 9 |
| 15 | -70.986 | 0.1 | air |  |
| 16 | 85.954 | 5.583 | 1.58913 / 61.2 | element 10 |
| 17 | -58.889 | 2 | 1.84666 / 23.8 | element 11 |
| 18 | -910.681 | d18 | air |  |
| 19 | -57.57 | 1.8 | 1.788 / 47.4 | element 12 |
| 20 | 50.018 | 3.583 | 1.84666 / 23.8 | element 13 |
| 21 | -2308.874 | d21 | air |  |
| 22 | infinity | 2 | air | stop |
| 23 | 1105.472 | 3.337 | 1.71999 / 50.3 | element 14 |
| 24 | -60.251 | 0.1 | air |  |
| 25 | 53.693 | 5.265 | 1.48749 / 70.3 | element 15 |
| 26 | -61.018 | 2 | 1.84666 / 23.8 | element 16 |
| 27 | -839.528 | d27 | air |  |
| 28 | 43.363 | 5.139 | 1.72825 / 28.4 | element 17 |
| 29 | -106.243 | 1.5 | 1.883 / 40.7 | element 18 |
| 30 | 33.8 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.7 | mm | 0.223 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 81 | mm | 0.324 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 390 | mm | 1.56 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 87.9 | mm | 0.352 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

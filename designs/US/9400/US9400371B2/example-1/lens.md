# Telephoto lens, 17 elements, 294.33 mm, f/4.08

- lens: US9400371B2/example-1
- source: US9400371B2
- example: Example 1, in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294.33
- f_number: 4.08
- half_field_deg: 2.155
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Image forming lens system and image pickup
apparatus using the same". It has 17 elements with spherical surfaces only. The focal length is
294.33 mm at f/4.08, with a half field of 2.155 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.155 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 265.067 | 5.2 | 1.58913 / 61.14 | element 1 |
| 2 | -1490.468 | 1 | air |  |
| 3 | 59.582 | 12.5 | 1.43875 / 94.93 | element 2 |
| 4 | 435.993 | 2 | 1.6968 / 55.53 | element 3 |
| 5 | 172.557 | 26.62 | air |  |
| 6 | 57.861 | 2 | 1.7725 / 49.6 | element 4 |
| 7 | 33.305 | 13.3 | 1.43875 / 94.93 | element 5 |
| 8 | -2433.738 | 3.83 | air |  |
| 9 | 1376.956 | 5.4 | 1.62588 / 35.7 | element 6 |
| 10 | -79.834 | 1.5 | 1.79952 / 42.22 | element 7 |
| 11 | 265.36 | 17.02 | air |  |
| 12 | 405.447 | 2 | 1.8081 / 22.76 | element 8 |
| 13 | -4629.782 | 1 | 1.64 / 60.08 | element 9 |
| 14 | 51.816 | 30.4 | air |  |
| 15 | infinity | 2.04 | air | stop |
| 16 | 43.323 | 1.76 | 1.84666 / 23.78 | element 10 |
| 17 | 28.126 | 4.81 | 1.48749 / 70.23 | element 11 |
| 18 | -260.562 | 12.64 | air |  |
| 19 | 76.376 | 3 | 1.80518 / 25.42 | element 12 |
| 20 | -77 | 1 | 1.603 / 65.44 | element 13 |
| 21 | 24.084 | 2.89 | air |  |
| 22 | -57.663 | 1.2 | 1.83481 / 42.71 | element 14 |
| 23 | 64.994 | 3.5 | air |  |
| 24 | 45.024 | 3.8 | 1.651 / 56.16 | element 15 |
| 25 | -77.402 | 2.19 | air |  |
| 26 | 40.47 | 1.5 | 1.755 / 52.32 | element 16 |
| 27 | 19.851 | 4.5 | 1.56732 / 42.82 | element 17 |
| 28 | 80.023 | 45.051074 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294.33 | mm | 1.18 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 11, 14 of the patent change with the object distance. The patent prints
  these spaces for a close distance too, but not how far away the object is. The lens is given at
  infinity only.

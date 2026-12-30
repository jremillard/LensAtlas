# Zoom lens, 18 elements, 81.6 to 392 mm, f/4.59 to 5.77

- lens: US9091841B2/example-1
- source: US9091841B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.6 to 392
- f_number: 4.59 to 5.77
- half_field_deg: 14.7 to 3.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus having
the zooming optical system, and method for manufacturing zooming optical system". It has 18 elements
with spherical surfaces only. The focal length is 81.6 to 392 mm at f/4.59 to 5.77, with a half
field of 14.7 to 3.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d21 | d27 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 81.6 | 4.59 | 14.7 | 12.385 | 42.241 | 8.98 | 39.432 | 18.379 | 52.412561 |
| 2 | 240 | 5 | 4.95 | 45.589 | 16.728 | 19.588 | 11.781 | 18.556 | 61.588594 |
| 3 | 392 | 5.77 | 3.05 | 51.052 | 2 | 17.98 | 2 | 19.067 | 81.727252 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 296.532 | 2.5 | 1.85026 / 32.35 | element 1 |
| 2 | 99.157 | 7.768 | 1.49782 / 82.51 | element 2 |
| 3 | -5648.049 | 0.1 | air |  |
| 4 | 107.361 | 6.853 | 1.49782 / 82.51 | element 3 |
| 5 | 1442.619 | 0.1 | air |  |
| 6 | 87.207 | 7.958 | 1.49782 / 82.51 | element 4 |
| 7 | 1442.621 | d7 | air |  |
| 8 | 1295.063 | 2 | 1.816 / 46.62 | element 5 |
| 9 | 43.784 | 5.132 | air |  |
| 10 | -72.122 | 2 | 1.603 / 65.46 | element 6 |
| 11 | 40.058 | 6.018 | 1.84666 / 23.78 | element 7 |
| 12 | -127.005 | 1.379 | air |  |
| 13 | -58.482 | 2 | 1.83481 / 42.72 | element 8 |
| 14 | 184.347 | d14 | air |  |
| 15 | 110.569 | 5.196 | 1.713 / 53.87 | element 9 |
| 16 | -65.335 | 0.2 | air |  |
| 17 | 280.819 | 6.998 | 1.49782 / 82.51 | element 10 |
| 18 | -46.06 | 1.8 | 1.95 / 29.37 | element 11 |
| 19 | -129.313 | d19 | air |  |
| 20 | -80.102 | 2 | 1.64 / 60.09 | element 12 |
| 21 | -422.53 | d21 | air |  |
| 22 | infinity | 2 | air | stop |
| 23 | 44.633 | 3.987 | 1.49782 / 82.51 | element 13 |
| 24 | 224.471 | 13.809 | air |  |
| 25 | 71.214 | 5.405 | 1.51742 / 52.3 | element 14 |
| 26 | -74.26 | 1.5 | 1.84666 / 23.78 | element 15 |
| 27 | -191.536 | d27 | air |  |
| 28 | -997.616 | 1.5 | 1.883 / 40.76 | element 16 |
| 29 | 24.061 | 7.006 | 1.64769 / 33.8 | element 17 |
| 30 | -45.482 | 1.665 | air |  |
| 31 | -29.745 | 1.5 | 1.816 / 46.62 | element 18 |
| 32 | -102.45 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.6 | mm | 0.326 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52.4 | mm | 0.21 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 240 | mm | 0.96 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.6 | mm | 0.246 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 392 | mm | 1.57 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.7 | mm | 0.327 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Zoom lens, 16 elements, 82 to 196 mm, f/2.88

- lens: US5309284A/embodiment-5
- source: US5309284A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 82 to 196
- f_number: 2.88
- half_field_deg: 14.94 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Great relative aperture telephoto zoom lens". It
has 16 elements with spherical surfaces only. The focal length is 82 to 196 mm at f/2.88, with a
half field of 14.94 to 6.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 20. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 82 | 2.88 | 14.94 | 3.4861 | 24.3188 | 18.2359 | 53.02325 |
| 2 | 196 | 2.88 | 6.1 | 40.0663 | 1.6965 | 4.2779 | 53.02364 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.391 | 9 | 1.49782 / 82.6 | element 1 |
| 2 | -472.38 | 11.8758 | air |  |
| 3 | 71.307 | 3.3 | 1.80458 / 25.5 | element 2 |
| 4 | 54.092 | 11.7 | 1.49782 / 82.6 | element 3 |
| 5 | 481.016 | 1.8529 | air |  |
| 6 | 1070.937 | 3.4 | 1.54814 / 45.9 | element 4 |
| 7 | 170.132 | d7 | air |  |
| 8 | -263.017 | 2 | 1.62041 / 60.3 | element 5 |
| 9 | 39.683 | 4.3 | air |  |
| 10 | -146.617 | 2 | 1.53996 / 59.7 | element 6 |
| 11 | 36.456 | 5.6 | 1.80458 / 25.5 | element 7 |
| 12 | 471.68 | 2.4 | air |  |
| 13 | -62.547 | 2.7 | 1.6935 / 53.8 | element 8 |
| 14 | 427.03 | d14 | air |  |
| 15 | 185.077 | 5 | 1.51835 / 60.3 | element 9 |
| 16 | -75.07 | 0.2 | air |  |
| 17 | 254.444 | 7 | 1.56384 / 60.8 | element 10 |
| 18 | -42.868 | 2.3 | 1.75692 / 31.7 | element 11 |
| 19 | -169.008 | d19 | air |  |
| 20 | 32.814 | 7 | 1.49782 / 82.6 | element 12 |
| 21 | 286.137 | 0.2 | air |  |
| 22 | 39.757 | 5 | 1.5168 / 64.1 | element 13 |
| 23 | 120.996 | 1 | air |  |
| 24 | 381.229 | 3 | 1.80384 / 33.9 | element 14 |
| 25 | 35.741 | 19.22 | air |  |
| 26 | 77.382 | 5.5 | 1.64831 / 33.8 | element 15 |
| 27 | -65.426 | 5.26 | air |  |
| 28 | -30.402 | 3 | 1.79668 / 45.4 | element 16 |
| 29 | -66.961 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 196 | mm | 0.784 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 53.0234 | mm | 0.212 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.0234 | mm | 0.212 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the third and the fourth lens group. It does not say at what
  distance, so surface 20 next to it is used.

# Zoom lens, 16 elements, 71.773 to 291.963 mm, f/4.59 to 5.79

- lens: US8049968B2/embodiment-3
- source: US8049968B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.773 to 291.963
- f_number: 4.59 to 5.79
- half_field_deg: 16.41 to 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 71.773 to 291.963 mm at f/4.59 to 5.79, with a half field of
16.41 to 4.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.773 | 4.59 | 16.412 | 1.65 | 28.9039 | 20.3493 | 13.6315 | 52.59213 |
| 2 | 140.0942 | 5.6 | 8.527 | 30.4176 | 15.7723 | 14.9521 | 9.766 | 77.133409 |
| 3 | 291.9632 | 5.79 | 4.123 | 65.7475 | 3.615 | 7.8202 | 1.5 | 98.396758 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.0392 | 5.6833 | 1.48749 / 70.44 | element 1 |
| 2 | 617.3294 | 0.2 | air |  |
| 3 | 88.8879 | 1.4 | 1.7859 / 43.93 | element 2 |
| 4 | 44.0278 | 8.0931 | 1.497 / 81.61 | element 3 |
| 5 | 526.7875 | d5 | air |  |
| 6 | 275.584 | 1 | 1.7725 / 49.62 | element 4 |
| 7 | 32.9367 | 2.9002 | air |  |
| 8 | -251.0357 | 1 | 1.48749 / 70.44 | element 5 |
| 9 | 25.3841 | 4.0675 | 1.6727 / 32.17 | element 6 |
| 10 | 135.9493 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 29.8854 | 5.0241 | 1.48749 / 70.44 | element 7 |
| 13 | -268.4437 | 2.0014 | air |  |
| 14 | -34.6079 | 1 | 1.7725 / 49.62 | element 8 |
| 15 | -94.7884 | d15 | air |  |
| 16 | -29.8468 | 2.7103 | 1.72825 / 28.32 | element 9 |
| 17 | -23.8487 | 0.1 | air |  |
| 18 | 70.8448 | 1 | 1.8061 / 33.27 | element 10 |
| 19 | 28.8852 | 8.2977 | 1.48749 / 70.44 | element 11 |
| 20 | -20.2504 | 1 | 1.8061 / 33.27 | element 12 |
| 21 | -42.2605 | 0.1 | air |  |
| 22 | 37.757 | 3.5 | 1.7725 / 49.62 | element 13 |
| 23 | 199.3442 | d23 | air |  |
| 24 | 97.6915 | 1 | 1.62041 / 60.34 | element 14 |
| 25 | 26.3176 | 2.9258 | air |  |
| 26 | -153.4459 | 2.5953 | 1.84666 / 23.78 | element 15 |
| 27 | -40.0547 | 1.2 | 1.7725 / 49.62 | element 16 |
| 28 | 200 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.773 | mm | 0.287 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52.592 | mm | 0.21 | printed | lens table of Embodiment 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 16.412 deg, position 1 | 21.633 | mm | 0.433 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 140.0942 | mm | 0.56 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 77.133 | mm | 0.309 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 291.9632 | mm | 1.17 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 98.397 | mm | 0.394 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Zoom lens, 21 elements, 72.097 to 193.975 mm, f/4.15

- lens: US9423598B2/example-2
- source: US9423598B2
- example: Numerical Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.097 to 193.975
- f_number: 4.15
- half_field_deg: 16.74 to 6.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SONY CORPORATION from the patent "Zoom lens and optical apparatus". It has 21
elements with spherical surfaces only. The focal length is 72.097 to 193.975 mm at f/4.15, with a
half field of 16.74 to 6.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 23 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d25 | d28 | d37 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.0971 | 4.153 | 16.7416 | 1.6826 | 19.5379 | 18.5419 | 8.8204 | 6.1943 | 40.549789 |
| 2 | 104.9932 | 4.1509 | 11.5407 | 20.5556 | 16.624 | 2.5828 | 4.8831 | 10.1316 | 40.481647 |
| 3 | 193.9747 | 4.1454 | 6.176 | 36.0624 | 1.2 | 2.5 | 2.5 | 12.5147 | 40.47024 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.203 | 2 | 2.001 / 29.1 | element 1 |
| 2 | 55.4766 | 7.77 | 1.497 / 81.6 | element 2 |
| 3 | 419.3327 | 0.15 | air |  |
| 4 | 51.0853 | 7.35 | 1.59282 / 68.6 | element 3 |
| 5 | 308.432 | d5 | air |  |
| 6 | -1503.5723 | 1.3 | 1.91082 / 35.3 | element 4 |
| 7 | 29.6452 | 6.65 | air |  |
| 8 | -136.7674 | 1.25 | 1.48749 / 70.4 | element 5 |
| 9 | 34.2978 | 3.68 | 1.92286 / 20.9 | element 6 |
| 10 | 2708.6639 | 2 | air |  |
| 11 | -49.5892 | 1.5 | 1.883 / 40.8 | element 7 |
| 12 | -400.1598 | d12 | air |  |
| 13 | -427.0509 | 2.36 | 1.83481 / 42.7 | element 8 |
| 14 | -71.1442 | 0.15 | air |  |
| 15 | 104.0471 | 3.27 | 1.60739 / 56.7 | element 9 |
| 16 | -76.8219 | 1.4 | 1.92286 / 20.9 | element 10 |
| 17 | -272.4746 | d17 | air |  |
| 18 | 58.3638 | 2.73 | 1.91082 / 35.3 | element 11 |
| 19 | 1316.0426 | 0.15 | air |  |
| 20 | 26.4985 | 4.6 | 1.497 / 81.6 | element 12 |
| 21 | 179.1786 | 1.25 | 1.90366 / 31.3 | element 13 |
| 22 | 26.01049 | 4 | air |  |
| 23 | infinity | 0.5 | air | stop |
| 24 | 45.7937 | 2.8 | 1.497 / 81.6 | element 14 |
| 25 | -443.3839 | d25 | air |  |
| 26 | 115.4683 | 2.4 | 1.84666 / 23.8 | element 15 |
| 27 | -71.4186 | 0.8 | 1.7859 / 43.9 | element 16 |
| 28 | 29.9919 | d28 | air |  |
| 29 | 31.3707 | 4.57 | 1.55332 / 71.7 | element 17 |
| 30 | -48.6845 | 0.9 | 1.92286 / 20.9 | element 18 |
| 31 | -78.7921 | 3.5 | air |  |
| 32 | 124.6055 | 1.7 | 1.72 / 50.3 | element 19 |
| 33 | 34.5372 | 6.5 | air |  |
| 34 | -158.5035 | 4.09 | 1.68893 / 31.2 | element 20 |
| 35 | -23.6711 | 1.2 | air |  |
| 36 | -23.6681 | 1.5 | 1.883 / 40.8 | element 21 |
| 37 | -110.5113 | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.0971 | mm | 0.288 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 104.9932 | mm | 0.42 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 193.9747 | mm | 0.776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.

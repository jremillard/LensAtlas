# Zoom lens, 15 elements, 36.22 to 101.35 mm, f/4

- lens: US4504124A/embodiment-4
- source: US4504124A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 101.35
- f_number: 4
- half_field_deg: 32 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 36.22 to 101.35 mm at f/4, with a half field of 32 to
12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36.22 | 4 | 32 | 0.89 | 14.77 | 11.05 | 50.866175 |
| 2 | 60.587 | 4 | not given | 12.35 | 8.45 | 6.02 | 60.531483 |
| 3 | 101.35 | 4 | 12 | 21.04 | 2.49 | 1.83 | 70.6033 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 197.9006 | 2.5 | 1.80518 / 25.43 | element 1 |
| 2 | 53.9572 | 0.5 | air |  |
| 3 | 54.566 | 6.8 | 1.58875 / 51.18 | element 2 |
| 4 | -150.4047 | 0.1 | air |  |
| 5 | 37.7484 | 5 | 1.58913 / 60.97 | element 3 |
| 6 | 109.16 | d6 | air |  |
| 7 | 156.3896 | 1.2 | 1.7725 / 49.66 | element 4 |
| 8 | 18.6251 | 2.5 | air |  |
| 9 | 33.5054 | 3.5 | 1.76182 / 26.55 | element 5 |
| 10 | -60 | 1 | 1.7859 / 44.18 | element 6 |
| 11 | 41.9828 | 2.5 | air |  |
| 12 | -30.9917 | 1 | 1.6968 / 55.52 | element 7 |
| 13 | 16.811 | 3.7 | 1.834 / 37.16 | element 8 |
| 14 | 97.8635 | d14 | air |  |
| 15 | 37.4489 | 3.5 | 1.51454 / 54.69 | element 9 |
| 16 | -41.1252 | 0.11 | air |  |
| 17 | 36.1897 | 3 | 1.58913 / 60.97 | element 10 |
| 18 | -73.6336 | 1 | air |  |
| 19 | -35.572 | 1 | 1.7552 / 27.51 | element 11 |
| 20 | 103.4385 | d20 | air |  |
| 21 | 55.0435 | 4.63 | 1.72 / 50.25 | element 12 |
| 22 | -59.1821 | 3.29 | air |  |
| 23 | -38.3969 | 1 | 1.834 / 37.16 | element 13 |
| 24 | 43.1907 | 2.1 | air |  |
| 25 | -155.7016 | 2.5 | 1.66672 / 48.32 | element 14 |
| 26 | -30.9272 | 0.1 | air |  |
| 27 | 110.2227 | 2.7 | 1.6968 / 55.52 | element 15 |
| 28 | -92.4991 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 60.587 | mm | 0.242 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 101.35 | mm | 0.405 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the text gives F/4 for the lenses of this invention, not for this table alone.
- Field: the text gives full angles of 64 to 24 degrees for the zoom range of the lenses of this
  invention, not for this table alone.
- Stop: the text says that it is just in front of the third lens group. Its distance is not printed.

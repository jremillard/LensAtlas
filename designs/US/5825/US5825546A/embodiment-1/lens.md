# Telephoto lens, 14 elements, 180 mm, f/4

- lens: US5825546A/embodiment-1
- source: US5825546A
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 180
- f_number: 4
- half_field_deg: 6.85
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Macro Photographic lens having long focal
length and vibration compensation". It has 14 elements with spherical surfaces only. The focal
length is 180 mm at f/4, with a half field of 6.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | half field (deg) | d5 | d8 | d14 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 180 | 4 | 6.85 | 6.0668 | 4.7377 | 40.4283 | 66.736065 |
| 2 | 432.2237 | not given | not given | not given | 12.838 | 16.0231 | 29.1429 | 66.735988 |
| 3 | 244.9444 | not given | not given | not given | 5.7795 | 33.4718 | 11.6942 | 66.735856 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.237 | 2.25 | 1.80384 / 33.9 | element 1 |
| 2 | 77.198 | 6.21 | 1.49782 / 82.6 | element 2 |
| 3 | -185.599 | 0.27 | air |  |
| 4 | 63.926 | 5.4 | 1.49782 / 82.6 | element 3 |
| 5 | 414.662 | d5 | air |  |
| 6 | 70.897 | 2.25 | 1.79631 / 40.9 | element 4 |
| 7 | 35.866 | 7.88 | 1.60311 / 60.7 | element 5 |
| 8 | 428.036 | d8 | air |  |
| 9 | 181.702 | 1.8 | 1.6228 / 57 | element 6 |
| 10 | 28.238 | 4.41 | 1.80384 / 33.9 | element 7 |
| 11 | 55.878 | 3.33 | air |  |
| 12 | -94.5 | 3.6 | 1.80518 / 25.4 | element 8 |
| 13 | -52.47 | 1.8 | 1.62041 / 60.3 | element 9 |
| 14 | 44.521 | d14 | air |  |
| 15 | -302.461 | 1.8 | 1.6727 / 32.2 | element 10 |
| 16 | 55.8 | 4.95 | 1.6172 / 54 | element 11 |
| 17 | -48.263 | 8.8 | air |  |
| 18 | 110.7 | 3.15 | 1.6175 / 30.8 | element 12 |
| 19 | 170.614 | 22.35 | air |  |
| 20 | -63 | 2.25 | 1.80454 / 39.6 | element 13 |
| 21 | 468.471 | 1.08 | air |  |
| 22 | 109.205 | 4.05 | 1.54814 / 45.9 | element 14 |
| 23 | -91.261 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 180 | mm | 0.72 | printed | lens table of Embodiment 1 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.002 | printed | lens table of Embodiment 1 in text.md |
| magnification_3 | magnification | position 3 | -1.0 |  | 0.004 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
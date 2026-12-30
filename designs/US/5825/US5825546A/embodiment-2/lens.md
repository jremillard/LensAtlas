# Telephoto lens, 15 elements, 180 mm, f/4

- lens: US5825546A/embodiment-2
- source: US5825546A
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 15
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
length and vibration compensation". It has 15 elements with spherical surfaces only. The focal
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

| position | object distance | focal length | F-number | half field (deg) | d5 | d8 | d14 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 180 | 4 | 6.85 | 6.0667 | 4.8434 | 40.3395 | 65.998281 |
| 2 | 432.1672 | not given | not given | not given | 12.8395 | 16.1314 | 29.0515 | 65.998505 |
| 3 | 245.0062 | not given | not given | not given | 6.0639 | 33.4778 | 11.7051 | 65.999018 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.237 | 2.25 | 1.80384 / 33.9 | element 1 |
| 2 | 77.198 | 6.2 | 1.49782 / 82.6 | element 2 |
| 3 | -185.599 | 0.3 | air |  |
| 4 | 63.926 | 5.4 | 1.49782 / 82.6 | element 3 |
| 5 | 414.66 | d5 | air |  |
| 6 | 70.897 | 2.25 | 1.79631 / 40.9 | element 4 |
| 7 | 35.866 | 7.9 | 1.60311 / 60.7 | element 5 |
| 8 | 428.039 | d8 | air |  |
| 9 | 194.013 | 1.8 | 1.6228 / 57 | element 6 |
| 10 | 28.238 | 4.4 | 1.80384 / 33.9 | element 7 |
| 11 | 56.085 | 3.35 | air |  |
| 12 | -94.012 | 3.6 | 1.80518 / 25.4 | element 8 |
| 13 | -52.47 | 1.8 | 1.62041 / 60.3 | element 9 |
| 14 | 45.324 | d14 | air |  |
| 15 | -298.17 | 1.8 | 1.6727 / 32.2 | element 10 |
| 16 | 55.8 | 4.95 | 1.6172 / 54 | element 11 |
| 17 | -48.381 | 8.8 | air |  |
| 18 | 110.751 | 4 | 1.6175 / 30.8 | element 12 |
| 19 | -104.762 | 1.1 | air |  |
| 20 | -98.59 | 2 | 1.6175 / 30.8 | element 13 |
| 21 | 170.315 | 18.91 | air |  |
| 22 | -62.962 | 2.25 | 1.80454 / 39.6 | element 14 |
| 23 | 509.9 | 1.1 | air |  |
| 24 | 109.909 | 4.1 | 1.54814 / 45.9 | element 15 |
| 25 | -91.101 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 180 | mm | 0.72 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.002 | printed | lens table of Embodiment 2 in text.md |
| magnification_3 | magnification | position 3 | -1.0 |  | 0.004 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
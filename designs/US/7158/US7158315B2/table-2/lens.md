# Zoom lens, 17 elements, 71.4 to 294 mm, f/3.92 to 5.79

- lens: US7158315B2/table-2
- source: US7158315B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 3.92 to 5.79
- half_field_deg: 17 to 4.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 71.4 to 294 mm at f/3.92 to 5.79, with a half field of
17 to 4.08 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 3.92 | 17.005 | 1.60134 | 26.58593 | 14.32441 | 40.00106 |
| 2 | 135.2 | 4.34 | 8.74 | 30.08411 | 16.4387 | 14.04027 | 48.12778 |
| 3 | 294 | 5.79 | 4.085 | 44.43064 | 1 | 14.43188 | 75.0015 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 393.7797 | 3.4666 | 1.51633 / 64.14 | element 1 |
| 2 | -393.7797 | 13.53509 | air |  |
| 3 | 72.1379 | 1.8 | 1.72825 / 28.46 | element 2 |
| 4 | 48.5919 | 9.3212 | 1.496999 / 81.54 | element 3 |
| 5 | -673.552 | d5 | air |  |
| 6 | -371.5827 | 1.4 | 1.804 / 46.57 | element 4 |
| 7 | 57.6115 | 3.0775 | air |  |
| 8 | -66.8503 | 1.4 | 1.743198 / 49.34 | element 5 |
| 9 | 39.7971 | 4.4329 | 1.84666 / 23.78 | element 6 |
| 10 | -120.0368 | 1.3565 | air |  |
| 11 | -48.2268 | 1.4 | 1.804 / 46.57 | element 7 |
| 12 | -623.8156 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 171.06 | 4.2202 | 1.639999 / 60.08 | element 8 |
| 15 | -51.8912 | 0.2 | air |  |
| 16 | 53.6971 | 5.9454 | 1.496999 / 81.54 | element 9 |
| 17 | -42.4415 | 1.4 | 1.800999 / 34.97 | element 10 |
| 18 | 798.2716 | 0.2 | air |  |
| 19 | 34.9966 | 3.3788 | 1.58913 / 61.13 | element 11 |
| 20 | 91.1723 | d20 | air |  |
| 21 | 224.4236 | 1.4 | 1.84666 / 23.78 | element 12 |
| 22 | 39.7038 | 3.2867 | 1.522494 / 59.84 | element 13 |
| 23 | -225.6684 | 6.3172 | air |  |
| 24 | 337.2025 | 3.1647 | 1.740769 / 27.79 | element 14 |
| 25 | -33.6532 | 0.2 | air |  |
| 26 | -34.9705 | 1.4 | 1.804 / 46.57 | element 15 |
| 27 | 41.8882 | 3.6016 | air |  |
| 28 | 48.8184 | 3.6441 | 1.647689 / 33.79 | element 16 |
| 29 | -72.7425 | 10.5386 | air |  |
| 30 | -22.2604 | 1.4 | 1.804 / 46.57 | element 17 |
| 31 | -42.1654 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 135.2 | mm | 0.541 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.

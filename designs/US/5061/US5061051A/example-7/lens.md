# Zoom lens, 14 elements, 8.75 to 66.61 mm, f/1.25 to 2.05

- lens: US5061051A/example-7
- source: US5061051A
- example: Example 7, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 66.61
- f_number: 1.25 to 2.05
- half_field_deg: 25.85 to 3.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens". It has 14 elements with
spherical surfaces only. The focal length is 8.75 to 66.61 mm at f/1.25 to 2.05, with a half field
of 25.85 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.0 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 8.75 | 1.25 | 25.85 | 0.9350 | 24.6750 | 1.4803 | 5.420182 |
| 2 | 24.1 | not given | not given | 15.9408 | 5.8191 | 5.3304 | 5.419548 |
| 3 | 66.61 | 2.05 | 3.3 | 24.3820 | 2.3036 | 0.4051 | 5.422583 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.227 | 1.4 | 1.80518 / 25.4 | element 1 |
| 2 | 32.93 | 7.5 | 1.51633 / 64.1 | element 2 |
| 3 | -144.362 | 0.2 | air |  |
| 4 | 30.433 | 4.8 | 1.60311 / 60.7 | element 3 |
| 5 | 178.698 | d5 | air |  |
| 6 | 38.078 | 0.7 | 1.7725 / 49.6 | element 4 |
| 7 | 11.706 | 3.85 | air |  |
| 8 | -13.895 | 0.65 | 1.713 / 53.9 | element 5 |
| 9 | 13.895 | 2.3 | 1.84666 / 23.8 | element 6 |
| 10 | 224.97 | d10 | air |  |
| 11 | -23.302 | 0.7 | 1.6968 / 55.5 | element 7 |
| 12 | -183.085 | d12 | air |  |
| 13 | 166.853 | 4.8 | 1.6968 / 55.5 | element 8 |
| 14 | -19.644 | 6 | air |  |
| 15 | 30.518 | 4 | 1.713 / 53.9 | element 9 |
| 16 | -59.257 | 1.6 | air |  |
| 17 | -21.792 | 0.8 | 1.84666 / 23.8 | element 10 |
| 18 | -99.134 | 0.2 | air |  |
| 19 | 19.453 | 2.5 | 1.51633 / 64.1 | element 11 |
| 20 | 34.393 | 12.5 | air |  |
| 21 | 31.417 | 3.3 | 1.51633 / 64.1 | element 12 |
| 22 | -31.417 | 0.2 | air |  |
| 23 | 21.608 | 0.7 | 1.834 / 37.2 | element 13 |
| 24 | 8.3 | 1.2 | air |  |
| 25 | 9.631 | 4.6 | 1.58913 / 61.2 | element 14 |
| 26 | -1139.758 | 2.32 | air |  |
| 27 | infinity | 5.66 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 24.1 | mm | 0.0964 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 66.61 | mm | 0.266 | printed | lens table of Example 7 in text.md |
| bf_1 | back focal length, from the last surface | position 1 | 5.42 | mm | 0.03 | printed | lens table of Example 7 in text.md |
| f_g1 | focal length, first group, surfaces 1 to 5 |  | 44.58 | mm | 0.357 | printed | lens table of Example 7 in text.md |
| f_g2 | focal length, second group, surfaces 6 to 10 |  | -10.16 | mm | 0.0813 | printed | lens table of Example 7 in text.md |
| f_g3 | focal length, third group, surfaces 11 to 12 |  | -38.39 | mm | 0.307 | printed | lens table of Example 7 in text.md |
| f_g4 | focal length, fourth group, surfaces 13 to 14 |  | 25.49 | mm | 0.204 | printed | lens table of Example 7 in text.md |
| f_g5 | focal length, fifth group, surfaces 15 to 26 |  | 26.5 | mm | 0.212 | printed | lens table of Example 7 in text.md |
| f_g51 | focal length, front part of the fifth group, surfaces 15 to 20 |  | 53.24 | mm | 0.426 | printed | lens table of Example 7 in text.md |
| f_g52 | focal length, rear part of the fifth group, surfaces 21 to 26 |  | 28.68 | mm | 0.229 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent prints a back focal length of 5.42 mm (from the last surface of the table), a total
  length of 104.99 mm and the exit pupil -231.4 mm from the image.

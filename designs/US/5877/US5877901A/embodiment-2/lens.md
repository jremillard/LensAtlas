# Zoom lens, 11 elements, 1.65 to 3.11 mm, f/1.4

- lens: US5877901A/embodiment-2
- source: US5877901A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.65 to 3.11
- f_number: 1.4
- half_field_deg: 90 to 86.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Super wide-angle zoom lens". It
has 11 elements with spherical surfaces only. The focal length is 1.65 to 3.11 mm at f/1.4, with a
half field of 90 to 86.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d23 |
|---|---|---|---|---|---|---|
| 1 | 1.65 | 1.4 | 90 | 18.97 | 1.62 | 0.003769 |
| 2 | 2.4 | 1.4 | 90 | 8.68 | 5.5 | 0.004988 |
| 3 | 3.11 | 1.4 | 86.6 | 3.54 | 9.16 | 0.005828 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.664 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 8.053 | 5.71 | air |  |
| 3 | -312.625 | 1.73 | 1.60311 / 60.7 | element 2 |
| 4 | 28.045 | 2.91 | air |  |
| 5 | -15.775 | 1.93 | 1.804 / 46.6 | element 3 |
| 6 | 8.704 | 7.06 | 1.72151 / 29.2 | element 4 |
| 7 | -21.013 | d7 | air |  |
| 8 | -28.537 | 7.6 | 1.70154 / 41.2 | element 5 |
| 9 | -10.346 | 1.2 | 1.84666 / 23.8 | element 6 |
| 10 | -17.703 | 0.1 | air |  |
| 11 | 23.358 | 2.51 | 1.7725 / 49.6 | element 7 |
| 12 | -100.531 | d12 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 14 | infinity | 1.7 | air |  |
| 15 | -16.417 | 2.7 | 1.84666 / 23.8 | element 8 |
| 16 | 9.452 | 3.8 | 1.64769 / 33.8 | element 9 |
| 17 | -42.359 | 0.1 | air |  |
| 18 | 27.924 | 4.72 | 1.6968 / 55.5 | element 10 |
| 19 | -18.319 | 0.1 | air |  |
| 20 | 11.093 | 3.01 | 1.7725 / 49.6 | element 11 |
| 21 | 27.64 | 5.58 | air |  |
| 22 | infinity | 3.5 | 1.49782 / 66.8 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.65 | mm | 0.0066 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 2.4 | mm | 0.05 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 3.11 | mm | 0.0124 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: not marked in the table. The text puts it between the positive second group and the third
  group, next to the plane filter that is taken as the stop here.
- The patent prints the distance from the last lens to the image, with the cover glass turned into
  air, as 7.92 mm. This is the last space plus the reduced thickness of the cover glass, so the
  image lies on the back of the glass.
- Field: super wide-angle lens with strong distortion. The printed image heights are 1.87, 2.75 and
  3.50 mm.

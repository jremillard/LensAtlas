# Zoom lens, 10 elements, 1.92 to 3.11 mm, f/1.5 to 1.4

- lens: US5877901A/embodiment-4
- source: US5877901A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.92 to 3.11
- f_number: 1.5 to 1.4
- half_field_deg: 90 to 89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Super wide-angle zoom lens". It
has 10 elements with spherical surfaces only. The focal length is 1.92 to 3.11 mm at f/1.5 to 1.4,
with a half field of 90 to 89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 |
|---|---|---|---|---|---|---|
| 1 | 1.92 | 1.5 | 90 | 18.97 | 1.9 | 0.001465 |
| 2 | 2.44 | 1.5 | 90 | 11.94 | 4.22 | 0.002271 |
| 3 | 3.11 | 1.4 | 89 | 6.34 | 7.22 | 0.001952 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.123 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 8.995 | 10.35 | air |  |
| 3 | -12.239 | 1.93 | 1.804 / 46.6 | element 2 |
| 4 | 9.073 | 7.06 | 1.74077 / 27.8 | element 3 |
| 5 | -22.851 | d5 | air |  |
| 6 | -34.24 | 7.6 | 1.70154 / 41.2 | element 4 |
| 7 | -9.969 | 1.21 | 1.84666 / 23.8 | element 5 |
| 8 | -17.364 | 0.1 | air |  |
| 9 | 21.921 | 2.51 | 1.7725 / 49.6 | element 6 |
| 10 | -374.823 | d10 | air |  |
| 11 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 12 | infinity | 1.9 | air |  |
| 13 | -15.278 | 2.7 | 1.84666 / 23.8 | element 7 |
| 14 | 10.546 | 3.8 | 1.64769 / 33.8 | element 8 |
| 15 | -47.414 | 0.1 | air |  |
| 16 | 24.119 | 4.72 | 1.6968 / 55.5 | element 9 |
| 17 | -18.574 | 0.1 | air |  |
| 18 | 10.045 | 3.01 | 1.7725 / 49.6 | element 10 |
| 19 | 19.703 | 5.36 | air |  |
| 20 | infinity | 3.5 | 1.49782 / 66.8 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.92 | mm | 0.00768 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 2.44 | mm | 0.00976 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 3.11 | mm | 0.0124 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: not marked in the table. The text puts it between the positive second group and the third
  group, next to the plane filter that is taken as the stop here.
- The patent prints the distance from the last lens to the image, with the cover glass turned into
  air, as 7.7 mm. This is the last space plus the reduced thickness of the cover glass, so the image
  lies on the back of the glass.
- Field: super wide-angle lens with strong distortion. The printed image heights are 1.98, 2.52 and
  3.20 mm.

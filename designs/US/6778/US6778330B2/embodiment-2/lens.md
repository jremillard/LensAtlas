# Telephoto lens, 4 elements, 36.852 to 37.651 mm, f/4

- lens: US6778330B2/embodiment-2
- source: US6778330B2
- example: Embodiment 2 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 36.852 to 37.651
- f_number: 4
- half_field_deg: 4.4
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope objective by PENTAX Corporation from the patent "Focusing apparatus of a telescopic lens system".
It has 4 elements with spherical surfaces only. The focal length is 36.852 to 37.651 mm at f/4, with
a half field of 4.4 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d3 | d7 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 37.13 | infinity | 4 | 4.4 | 12.118 | 13.091 | 0.5 |
| 2 | 37.131 | 1892.1 | not given | not given | 12.118 | 13.834 | 0.4999982 |
| 3 | 37.651 | 1919.1 | not given | not given | 14.195 | 13.091 | 0.4999932 |
| 4 | 36.852 | 1879.7 | not given | not given | 10.976 | 14.233 | 0.5000029 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.595 | 2.5 | 1.51633 / 64.1 | element 1 |
| 2 | -25.986 | 1.2 | 1.62004 / 36.3 | element 2 |
| 3 | 147.545 | d3 | air |  |
| 4 | 11.467 | 1.5 | 1.51633 / 64.1 | element 3 |
| 5 | 30.126 | 2 | air |  |
| 6 | 9.019 | 1.2 | 1.62004 / 36.3 | element 4 |
| 7 | 6.5 | d7 | air |  |
| 8 | infinity | 2.35 | 1.51633 / 64.1 | filter or cover glass |
| 9 | infinity | 5.2 | air |  |
| 10 | infinity | 1 | 1.51633 / 64.1 | filter or cover glass |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.13 | mm | 0.149 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.22278 | printed | Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.02 |  | 0.0004 | printed | Embodiment 2 in text.md |
| magnification_3 | magnification | position 3 | -0.02 |  | 0.0004 | printed | Embodiment 2 in text.md |
| magnification_4 | magnification | position 4 | -0.02 |  | 0.0004 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 2, 3 and 4 show three ways to focus on the same distance: by moving the whole lens, the
  first group or the second group. The object distances are calculated from the printed spaces; the
  magnifications of -0.02 follow.
- The table was read by an AI from the text of the patent and traced before it was taken.

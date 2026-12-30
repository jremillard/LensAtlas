# Telephoto lens, 4 elements, 36.872 to 37.309 mm, f/4

- lens: US6778330B2/embodiment-1
- source: US6778330B2
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 36.872 to 37.309
- f_number: 4
- half_field_deg: 4.4
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope objective by PENTAX Corporation from the patent "Focusing apparatus of a telescopic lens system".
It has 4 elements with spherical surfaces only. The focal length is 36.872 to 37.309 mm at f/4, with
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
| 1 | 37.1 | infinity | 4 | 4.4 | 11.14 | 11.992 | 0.5 |
| 2 | 37.102 | 1896.5 | not given | not given | 11.14 | 12.734 | 0.4999976 |
| 3 | 37.309 | 1906.1 | not given | not given | 12.531 | 11.992 | 0.5000074 |
| 4 | 36.872 | 1885 | not given | not given | 9.57 | 13.562 | 0.4999885 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.276 | 2.5 | 1.51633 / 64.1 | element 1 |
| 2 | -20.958 | 1.2 | 1.60342 / 38 | element 2 |
| 3 | 316.548 | d3 | air |  |
| 4 | 11.057 | 1.5 | 1.51633 / 64.1 | element 3 |
| 5 | 26.198 | 1.887 | air |  |
| 6 | 9.813 | 1.2 | 1.60342 / 38 | element 4 |
| 7 | 6.5 | d7 | air |  |
| 8 | infinity | 2.35 | 1.51633 / 64.1 | filter or cover glass |
| 9 | infinity | 5.2 | air |  |
| 10 | infinity | 1 | 1.51633 / 64.1 | filter or cover glass |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.1 | mm | 0.148 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.2226 | printed | Embodiment 1 in text.md |
| magnification_2 | magnification | position 2 | -0.02 |  | 0.0004 | printed | Embodiment 1 in text.md |
| magnification_3 | magnification | position 3 | -0.02 |  | 0.0004 | printed | Embodiment 1 in text.md |
| magnification_4 | magnification | position 4 | -0.02 |  | 0.0004 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 2, 3 and 4 show three ways to focus on the same distance: by moving the whole lens, the
  first group or the second group. The object distances are calculated from the printed spaces; the
  magnifications of -0.02 follow.
- The table was read by an AI from the text of the patent and traced before it was taken.

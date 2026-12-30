# Telephoto lens, 4 elements, 36.884 to 37.145 mm, f/4

- lens: US6778330B2/embodiment-4
- source: US6778330B2
- example: Embodiment 4 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 36.884 to 37.145
- f_number: 4
- half_field_deg: 4.4
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope objective by PENTAX Corporation from the patent "Focusing apparatus of a telescopic lens system".
It has 4 elements with spherical surfaces only. The focal length is 36.884 to 37.145 mm at f/4, with
a half field of 4.4 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 37.06 | infinity | 4 | 4.4 | 14.581 | 9.074 | 0.5 |
| 2 | 37.056 | 1893.9 | not given | not given | 14.581 | 9.815 | 0.5000144 |
| 3 | 37.145 | 1898.1 | not given | not given | 15.695 | 9.074 | 0.5000039 |
| 4 | 36.884 | 1884.6 | not given | not given | 12.397 | 11.258 | 0.5000037 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.637 | 2.5 | 1.497 / 81.6 | element 1 |
| 2 | -16.82 | 0.2 | air |  |
| 3 | -16.253 | 1.2 | 1.54072 / 47.2 | element 2 |
| 4 | 341.443 | d4 | air |  |
| 5 | 11.454 | 1.5 | 1.58913 / 61.2 | element 3 |
| 6 | 23.116 | 1.167 | air |  |
| 7 | 10.328 | 1.2 | 1.56732 / 42.8 | element 4 |
| 8 | 6.5 | d8 | air |  |
| 9 | infinity | 2.35 | 1.51633 / 64.1 | filter or cover glass |
| 10 | infinity | 5.2 | air |  |
| 11 | infinity | 1 | 1.51633 / 64.1 | filter or cover glass |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.06 | mm | 0.148 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.22236 | printed | Embodiment 4 in text.md |
| magnification_2 | magnification | position 2 | -0.02 |  | 0.0004 | printed | Embodiment 4 in text.md |
| magnification_3 | magnification | position 3 | -0.02 |  | 0.0004 | printed | Embodiment 4 in text.md |
| magnification_4 | magnification | position 4 | -0.02 |  | 0.0004 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 2, 3 and 4 show three ways to focus on the same distance: by moving the whole lens, the
  first group or the second group. The object distances are calculated from the printed spaces; the
  magnifications of -0.02 follow.
- The table was read by an AI from the text of the patent and traced before it was taken.

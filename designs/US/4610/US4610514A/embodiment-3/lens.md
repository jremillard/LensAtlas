# Telephoto lens, 7 elements, 95.014 to 100 mm, f/2.8

- lens: US4610514A/embodiment-3
- source: US4610514A
- example: TABLE 3 (Embodiment 3) in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 95.014 to 100
- f_number: 2.8
- half_field_deg: 9
- magnification: 0 and -1/10
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system". It has
7 elements with spherical surfaces only. The focal length is 95.014 to 100 mm at f/2.8, with a half
field of 9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d7 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | infinity | 2.8 | 9 | 14.36 | 24.66 | 31.70861 |
| 2 | 95.014 | 1034.6 | not given | not given | 19.79 | 19.23 | 31.70847 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.67 | 5.38 | 1.6127 / 58.5 | element 1 |
| 2 | -1606.64 | 0.15 | air |  |
| 3 | 38.45 | 5.4 | 1.6127 / 58.5 | element 2 |
| 4 | 89.07 | 0.15 | air |  |
| 5 | 20.33 | 4.78 | 1.671 / 51.7 | element 3 |
| 6 | 47.84 | 1.5 | 1.7552 / 27.5 | element 4 |
| 7 | 16.42 | d7 | air |  |
| 8 | 9885.29 | 1.28 | 1.8052 / 25.4 | element 5 |
| 9 | -58.06 | 1.03 | 1.6584 / 50.9 | element 6 |
| 10 | 29.61 | d10 | air |  |
| 11 | 47.11 | 4.48 | 1.5168 / 64.1 | element 7 |
| 12 | -254.33 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | TABLE 3 (Embodiment 3) in text.md |
| m_near | magnification | position 2 | -0.1 |  | 0.03 | printed | TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives no place for the stop, only that it stands between the first and the second group.
  Surface 8, the front of the second group, is used here.
- The object distance of position 2 is not printed. It is calculated so that the film stays in its
  place; the magnification is then -0.1006 (printed 1/10).
- The table was read by an AI from the text of the patent and traced before it was taken.

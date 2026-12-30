# Telephoto lens, 7 elements, 95.721 to 100 mm, f/2.8

- lens: US4610514A/embodiment-5
- source: US4610514A
- example: TABLE 5 (Embodiment 5) in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 95.721 to 100
- f_number: 2.8
- half_field_deg: 9
- magnification: 0 and -1/10
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system". It has
7 elements with spherical surfaces only. The focal length is 95.721 to 100 mm at f/2.8, with a half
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
| 1 | 100 | infinity | 2.8 | 9 | 15.43 | 19.99 | 33.53403 |
| 2 | 95.721 | 1033.4 | not given | not given | 21.5 | 13.92 | 33.53377 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.93 | 5.07 | 1.6031 / 60.7 | element 1 |
| 2 | -717.67 | 0.15 | air |  |
| 3 | 38.53 | 8.28 | 1.6031 / 60.7 | element 2 |
| 4 | 68.32 | 0.25 | air |  |
| 5 | 21.05 | 4.51 | 1.67 / 57.1 | element 3 |
| 6 | 54.18 | 2.08 | 1.7174 / 29.4 | element 4 |
| 7 | 16.51 | d7 | air |  |
| 8 | 318.73 | 2.33 | 1.8052 / 25.4 | element 5 |
| 9 | -55.68 | 1.03 | 1.7883 / 47.3 | element 6 |
| 10 | 31.58 | d10 | air |  |
| 11 | 47.4 | 3.76 | 1.5173 / 69.4 | element 7 |
| 12 | -92.13 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | TABLE 5 (Embodiment 5) in text.md |
| m_near | magnification | position 2 | -0.1 |  | 0.03 | printed | TABLE 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives no place for the stop, only that it stands between the first and the second group.
  Surface 8, the front of the second group, is used here.
- The object distance of position 2 is not printed. It is calculated so that the film stays in its
  place; the magnification is then -0.1016 (printed 1/10).
- The table was read by an AI from the text of the patent and traced before it was taken.

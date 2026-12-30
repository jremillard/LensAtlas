# Telephoto lens, 7 elements, 90.115 to 100 mm, f/4

- lens: US4610514A/embodiment-6
- source: US4610514A
- example: TABLE 6 (Embodiment 6) in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 90.115 to 100
- f_number: 4
- half_field_deg: 6.25
- magnification: 0 and -1/10
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system". It has
7 elements with spherical surfaces only. The focal length is 90.115 to 100 mm at f/4, with a half
field of 6.25 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d8 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | infinity | 4 | 6.25 | 13.58 | 11.4 | 41.24574 |
| 2 | 90.115 | 912.4 | not given | not given | 19.37 | 5.61 | 41.24513 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.69 | 4 | 1.5173 / 69.4 | element 1 |
| 2 | -408.24 | 0.15 | air |  |
| 3 | 27.01 | 5 | 1.4952 / 79.7 | element 2 |
| 4 | 169.78 | 1.06 | air |  |
| 5 | 409.74 | 1.79 | 1.733 / 28.2 | element 3 |
| 6 | 47.41 | 0.25 | air |  |
| 7 | 18.45 | 2.05 | 1.6661 / 48 | element 4 |
| 8 | 14.98 | d8 | air |  |
| 9 | -359.92 | 2.3 | 1.8052 / 25.4 | element 5 |
| 10 | -38.89 | 1.02 | 1.6195 / 43.1 | element 6 |
| 11 | 26.98 | d11 | air |  |
| 12 | 84.12 | 2.05 | 1.5112 / 51 | element 7 |
| 13 | -107.7 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | TABLE 6 (Embodiment 6) in text.md |
| m_near | magnification | position 2 | -0.1 |  | 0.03 | printed | TABLE 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives no place for the stop, only that it stands between the first and the second group.
  Surface 9, the front of the second group, is used here.
- The text for the near setting names d_10 = 5.61, but the asterisk of the table and the sum of the
  spaces show that d_11 is meant.
- The object distance of position 2 is not printed. It is calculated so that the film stays in its
  place; the magnification is then -0.1145 (printed 1/10).
- The table was read by an AI from the text of the patent and traced before it was taken.

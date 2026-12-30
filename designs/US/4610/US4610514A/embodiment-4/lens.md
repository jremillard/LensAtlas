# Telephoto lens, 7 elements, 97.932 to 100 mm, f/2.5

- lens: US4610514A/embodiment-4
- source: US4610514A
- example: TABLE 4 (Embodiment 4) in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 97.932 to 100
- f_number: 2.5
- half_field_deg: 12
- magnification: 0 and -1/10
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system". It has
7 elements with spherical surfaces only. The focal length is 97.932 to 100 mm at f/2.5, with a half
field of 12 degrees. The table gives 2 positions.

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
| 1 | 100 | infinity | 2.5 | 12 | 11.14 | 24.61 | 44.30095 |
| 2 | 97.932 | 1042.6 | not given | not given | 16.73 | 19.02 | 44.30116 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.52 | 6.75 | 1.6177 / 49.8 | element 1 |
| 2 | -524.87 | 0.15 | air |  |
| 3 | 41.56 | 3.59 | 1.6176 / 52.7 | element 2 |
| 4 | 84.59 | 0.25 | air |  |
| 5 | 22.56 | 5.7 | 1.6779 / 55.4 | element 3 |
| 6 | 57.04 | 1.51 | 1.7006 / 27.6 | element 4 |
| 7 | 17.56 | d7 | air |  |
| 8 | -368.71 | 2.33 | 1.8052 / 25.4 | element 5 |
| 9 | -67.95 | 1.04 | 1.6779 / 55.4 | element 6 |
| 10 | 35.71 | d10 | air |  |
| 11 | 71.4 | 5.5 | 1.4952 / 79.7 | element 7 |
| 12 | -65.45 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | TABLE 4 (Embodiment 4) in text.md |
| m_near | magnification | position 2 | -0.1 |  | 0.03 | printed | TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives no place for the stop, only that it stands between the first and the second group.
  Surface 8, the front of the second group, is used here.
- The object distance of position 2 is not printed. It is calculated so that the film stays in its
  place; the magnification is then -0.1015 (printed 1/10).
- The table was read by an AI from the text of the patent and traced before it was taken.

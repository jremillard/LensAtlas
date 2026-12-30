# Telephoto lens, 7 elements, 93.809 to 100 mm, f/2.8

- lens: US4610514A/embodiment-1
- source: US4610514A
- example: TABLE 1 (Embodiment 1) in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 93.809 to 100
- f_number: 2.8
- half_field_deg: 9
- magnification: 0 and -1/10
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system". It has
7 elements with spherical surfaces only. The focal length is 93.809 to 100 mm at f/2.8, with a half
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
| 1 | 100 | infinity | 2.8 | 9 | 12.54 | 25.12 | 28.595 |
| 2 | 93.809 | 1032.7 | not given | not given | 19.23 | 18.42 | 28.60518 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.18 | 7.38 | 1.6073 / 59.5 | element 1 |
| 2 | -10595.16 | 0.15 | air |  |
| 3 | 37.86 | 4.81 | 1.6073 / 59.5 | element 2 |
| 4 | 93.44 | 0.15 | air |  |
| 5 | 20.89 | 6 | 1.6689 / 45 | element 3 |
| 6 | 50.14 | 1.55 | 1.8052 / 25.4 | element 4 |
| 7 | 16.48 | d7 | air |  |
| 8 | 204.27 | 1.28 | 1.8052 / 25.4 | element 5 |
| 9 | -83.35 | 1.03 | 1.6779 / 53.4 | element 6 |
| 10 | 31.35 | d10 | air |  |
| 11 | 44.09 | 6.08 | 1.5111 / 60.5 | element 7 |
| 12 | 819.02 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | TABLE 1 (Embodiment 1) in text.md |
| m_near | magnification | position 2 | -0.1 |  | 0.03 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives no place for the stop, only that it stands between the first and the second group.
  Surface 8, the front of the second group, is used here.
- The object distance of position 2 is not printed. It is calculated so that the film stays in its
  place; the magnification is then -0.1005 (printed 1/10).
- The table was read by an AI from the text of the patent and traced before it was taken.

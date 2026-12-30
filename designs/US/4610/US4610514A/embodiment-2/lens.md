# Telephoto lens, 7 elements, 94.435 to 100 mm, f/2.8

- lens: US4610514A/embodiment-2
- source: US4610514A
- example: TABLE 2 (Embodiment 2) in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 94.435 to 100
- f_number: 2.8
- half_field_deg: 9
- magnification: 0 and -1/10
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system". It has
7 elements with spherical surfaces only. The focal length is 94.435 to 100 mm at f/2.8, with a half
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
| 1 | 100 | infinity | 2.8 | 9 | 15.57 | 20.37 | 35.11921 |
| 2 | 94.435 | 1033.3 | not given | not given | 21.67 | 14.27 | 35.11955 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.47 | 3.82 | 1.6177 / 55.2 | element 1 |
| 2 | 2288.53 | 0.15 | air |  |
| 3 | 38.76 | 7.49 | 1.6177 / 55.2 | element 2 |
| 4 | 75.59 | 0.25 | air |  |
| 5 | 21.2 | 4.23 | 1.67 / 57.1 | element 3 |
| 6 | 53.87 | 1.5 | 1.7006 / 27.6 | element 4 |
| 7 | 16.95 | d7 | air |  |
| 8 | 1371.19 | 2.33 | 1.8052 / 25.4 | element 5 |
| 9 | -55.06 | 1.03 | 1.67 / 57.1 | element 6 |
| 10 | 30.01 | d10 | air |  |
| 11 | 45.07 | 3.01 | 1.4952 / 79.7 | element 7 |
| 12 | -195.3 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | TABLE 2 (Embodiment 2) in text.md |
| m_near | magnification | position 2 | -0.1 |  | 0.03 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives no place for the stop, only that it stands between the first and the second group.
  Surface 8, the front of the second group, is used here.
- Space d_10 is printed as 20.97. It is taken as 20.37: then the focal length is 99.98 (printed 100,
  with 20.97 it is 100.39), and the film stays in its place when the lens is focused, as in all the
  other embodiments.
- The object distance of position 2 is not printed. It is calculated so that the film stays in its
  place; the magnification is then -0.1010 (printed 1/10).
- The table was read by an AI from the text of the patent and traced before it was taken.

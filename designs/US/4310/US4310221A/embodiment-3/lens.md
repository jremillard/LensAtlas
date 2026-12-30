# Zoom lens, 6 elements, 94.276 to 100 mm, f/2.8

- lens: US4310221A/embodiment-3
- source: US4310221A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 94.276 to 100
- f_number: 2.8
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable soft-focus lens". It has 6 elements
with spherical surfaces only. The focal length is 94.276 to 100 mm at f/2.8, with a half field of
12.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 |
|---|---|---|---|---|---|
| 1 | 100 | 2.8 | 12.2 | 7 | 68.46646 |
| 2 | 94.276 | not given | not given | 12.5 | 52.39019 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.359 | 6 | 1.58913 / 61.1 | element 1 |
| 2 | 93.471 | 0.15 | air |  |
| 3 | 54.505 | 8 | 1.7725 / 49.6 | element 2 |
| 4 | -90.008 | 2 | 1.72825 / 28.5 | element 3 |
| 5 | 98.768 | d5 | air |  |
| 6 | -90.867 | 1.5 | 1.6968 / 55.5 | element 4 |
| 7 | 30.044 | 6.44 | air |  |
| 8 | 132.58 | 1.5 | 1.64328 / 47.9 | element 5 |
| 9 | 26.314 | 8 | 1.713 / 53.9 | element 6 |
| 10 | -60.71 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: from surface 5 on the thicknesses stand one line too low in the table (2, 1.5,
  6.44, 1.5 and 8 for surfaces 6 to 10). They are moved up by one line, and the 2.0 is added to the
  variable space (5.0 and 10.5 are printed). The focal length is then 100.00 mm and all printed
  aberration coefficients of both states follow to three digits.
- Position 1 is the ordinary state, position 2 the soft-focus state. All other numbers are printed
  for the first.
- The table was read by an AI from the text of the patent and traced before it was taken.

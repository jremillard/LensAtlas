# Zoom lens, 6 elements, 92.362 to 100 mm, f/2.8

- lens: US4310221A/embodiment-2
- source: US4310221A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 92.362 to 100
- f_number: 2.8
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable soft-focus lens". It has 6 elements
with spherical surfaces only. The focal length is 92.362 to 100 mm at f/2.8, with a half field of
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
| 1 | 100 | 2.8 | 12.2 | 6.5 | 62.67648 |
| 2 | 92.362 | not given | not given | 11.5 | 42.60337 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.82 | 6 | 1.58913 / 61.1 | element 1 |
| 2 | 125.11 | 0.15 | air |  |
| 3 | 45.747 | 7.3 | 1.7725 / 49.6 | element 2 |
| 4 | -96.308 | 2 | 1.6727 / 32.1 | element 3 |
| 5 | 76.176 | d5 | air |  |
| 6 | -141.85 | 1.5 | 1.757 / 47.9 | element 4 |
| 7 | 27.72 | 14.31 | air |  |
| 8 | 122.93 | 1.5 | 1.7352 / 41.1 | element 5 |
| 9 | 29.454 | 7.5 | 1.7725 / 49.6 | element 6 |
| 10 | -86.789 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of element 5 is printed as 1.2352 and taken as 1.7352. The focal
  length and the printed Petzval coefficients then follow.
- Position 1 is the ordinary state, position 2 the soft-focus state. All other numbers are printed
  for the first.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Petzval telescope objective f 508.6 mm, F/4

- lens: US4400065A/example
- source: US4400065A
- example: The table in text.md
- type: telescope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 508.6
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

An objective of two widely spaced doublets for an amateur telescope that can be used for low and
high magnification and as a camera lens. An iris diaphragm close to the rear doublet lets the
observer choose the size of the exit pupil.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at the d line, as printed.

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter 126. It is the printed free diameter of the front lens (F/4).
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 411.43 | 16 | 1.5168 / 64.2 | BK7 |
| 2 | -544.15 | 6 | air |  |
| 3 | -501.7 | 12 | 1.6477 / 33.8 | SF12 |
| 4 | -6890 | 480 | air |  |
| 5 | 253.263 | 8 | 1.5168 / 64.2 | BK7 |
| 6 | -253.263 | 8 | 1.6477 / 33.8 | SF12, cemented |
| 7 | -1386 | 231.1569 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 508.6 | mm | 2.03 | printed | table in text.md |
| length | front vertex to the focus |  | 755 | mm | 8 | printed | text.md, "approximately" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: an iris close in front of surface 5. The distance is not printed, so
  surface 5 itself is used.
- Surfaces 6 of the two rear lenses have the same radius and no gap, so they are taken as cemented.
- The table was read by an AI from the text of the patent and traced before it was taken.

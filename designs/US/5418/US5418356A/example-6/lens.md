# Document scanner lens, 1 elements, 17.106 mm, f/16

- lens: US5418356A/example-6
- source: US5418356A
- example: Example 6, table 6 in text.md
- type: document scanner lens
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.106
- f_number: 16
- magnification: -0.451
- wavelength_um: 0.5876
- reading: AI

## Description

The lens of a hand-held bar code reader by Asahi (Pentax), from the patent "Reading optical system".
It is a single meniscus with its hollow side towards the stop. The small opening of f/16 and the
single color of the light make more lenses unnecessary.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 51.484 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.7 | air | stop |
| 2 | -6.64 | 1.5 | 1.51633 / 64.1 | element 1 |
| 3 | -4.082 | 26.07832 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_656 | focal length | at 656.3 nm, where the glass has the index 1.51386 | 17.2 | mm | 0.034 | printed | table 6 in text.md |
| magnification | lateral magnification | at 656.3 nm | -0.451 |  | 0.003 | printed | table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length of 17.2 mm fits only for red light. At 656.3 nm, where the glass of the
  table has the index 1.51386, the table gives 17.197 mm; at the d line it gives 17.106 mm. The
  patent says that filters let only the light of the light-emitting diodes pass.
- The index and Abbe number are at the d line, as in the table.
- The object distance is calculated from the printed magnification at 656.3 nm.
- The stop stands in front of the lens. Here d1 is its distance and d2 the thickness of the lens:
  only so do the focal lengths of examples 3 to 8 fit.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Camera lens, 7 elements, 152.609 mm, f/4.4

- lens: US4394071A/embodiment-5
- source: US4394071A
- example: 5th Embodiment in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 152.609
- f_number: 4.4
- half_field_deg: 20.45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon with a second lens group that swings in between it and the film and makes the
focal length half as long again. This is the lens with the added group, seven elements in all. The
focal length is 152.609 mm at f/4.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.595 | 10.717 | 1.7725 / 49.6 | element 1 |
| 2 | 109.667 | 3.089 | air |  |
| 3 | -158.806 | 5.266 | 1.72151 / 29.2 | element 2 |
| 4 | 32.754 | 3.555 | air |  |
| 5 | 260.171 | 2.054 | 1.58144 / 40.7 | element 3 |
| 6 | 38.414 | 8.584 | 1.8061 / 40.9 | element 4 |
| 7 | -77.985 | 4.213 | air |  |
| 8 | infinity | 4.475 | air | stop |
| 9 | infinity | 5.055 | 1.5927 / 35.3 | element 5 |
| 10 | -36.773 | 2.288 | air |  |
| 11 | -33.662 | 2.043 | 1.7725 / 49.6 | element 6 |
| 12 | 94.561 | 0.263 | air |  |
| 13 | 66.521 | 10.533 | 1.49831 / 65 | element 7 |
| 14 | -631.474 | 87.07747 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 152.609 | mm | 0.61 | printed | 5th Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 0 in the patent means flat.
- The patent prints a back focus of 89.070; from the table it is 87.08. The focal length is right to
  5 digits, so 89.070 is read as a misprint of 87.070. Not compared.
- The table of this embodiment prints only the added lens; surfaces 1 to 7 are the main lens,
  printed once at the head of the tables.
- The table was read by an AI from the text of the patent and traced before it was taken.

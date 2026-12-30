# Symmetrical copying lens, 6 elements, 150 mm, f/4.5

- lens: US3609013A/embodiment
- source: US3609013A
- example: Embodiment
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 150
- f_number: 4.5
- half_field_deg: 26.5
- magnification: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens for one to one, by Ricoh. The rear half is the mirror image of the front half, so
distortion, coma and lateral color cancel. The patent says that it resolves 20 lines per millimeter
over the whole field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 277.928 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.7086 | 5.7938 | 1.717 / 47.9 | element 1 |
| 2 | 302.671 | 8.4908 | 1.62588 / 35.6 | element 2 |
| 3 | 31.306 | 2.747 | air |  |
| 4 | 44.7014 | 3.696 | 1.68578 / 44 | element 3 |
| 5 | 67.3649 | 3.5461 | air |  |
| 6 | infinity | 3.5461 | air | stop |
| 7 | -67.3649 | 3.696 | 1.68578 / 44 | element 4 |
| 8 | -44.7014 | 2.747 | air |  |
| 9 | -31.306 | 8.4908 | 1.62588 / 35.6 | element 5 |
| 10 | -302.671 | 5.7938 | 1.717 / 47.9 | element 6 |
| 11 | -42.7086 | 277.9275 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 150 | mm | 0.6 | printed | text: "when f = 150" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the lens in fractions of the focal length and once more for a focal length of
  150 mm. The second table has lost its decimal points and is rounded, so the fractions times 150
  are used here.
- Object distance: calculated for the magnification of 1 : 1 that the patent names. It is not
  printed.
- Stop: in the middle of the central air space, from the symmetry. The table does not mark it.
- Aperture: the patent does not say whether f/4.5 holds for an object far away or for one to one. It
  is taken as focal length divided by diameter.
- Field: a field angle of 53 degrees is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

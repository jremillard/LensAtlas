# Small camera lens, 2 plastic elements with odd aspheric terms, 0.805 mm

- lens: US6873474B2/embodiment-1
- source: US6873474B2
- example: Embodiment 1, tables 1 and 2 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.80462
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens by Fujinon for phones, from the patent "Imaging lens". Two plastic lenses stand
behind the stop. The second one has odd powers in its aspheric faces, which shape the middle and the
edge of the lens separately and flatten the field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.221 | air | stop |
| 2 | 0.753 | 0.271 | 1.53105 / 55.5 | element 1, asphere |
| 3 | 3.289 | 0.287 | air | asphere |
| 4 | 0.522 | 0.219 | 1.53105 / 55.5 | element 2, asphere |
| 5 | 6 | 0.4255272 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -6.876 | 0 | 3.201E-01 | 0 | 5.713E+00 | 0 | -3.762E+01 | 0 | 7.196E+01 |
| 3 | -2.215 | 0 | -4.04E+00 | 0 | 2.005E+01 | 0 | -9.325E+01 | 0 | 1.793E+02 |
| 4 | -0.6629 | -6.197E-01 | 5.519E+00 | -2.176E+01 | -1.827E+01 | 2.79E+01 | 4.552E+01 | 6.263E+02 | -1.687E+03 |
| 5 | -1.6259 | 1.461E+00 | -1.033E+00 | -1.085E+01 | -2.121E+00 | 1.624E+01 | -7.386E+01 | 2.459E+02 | -2.454E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| Bf/D2 | paraxial focus from the last surface divided by the thickness of surface 3 |  | 1.48 |  | 0.01 | printed | Embodiment 1, table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the focal length, the F-number or the field. The focal length follows
  from the table.
- The table prints a last distance of 0.543. The light comes together 0.426 mm behind the last face,
  and this agrees with the ratio Bf/D2 of table 9. The printed distance is longer by the shift of a
  cover glass, which the table does not list (about a third of its thickness).
- The formula of the patent has 1 - K c^2 r^2 under the root, so a sphere has K = 1. The conic
  constant here is one less.
- The table was read by an AI from the text of the patent and traced before it was taken.

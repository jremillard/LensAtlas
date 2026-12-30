# Small camera lens, 2 plastic elements with odd aspheric terms, 1 mm

- lens: US6873474B2/embodiment-2
- source: US6873474B2
- example: Embodiment 2, tables 3 and 4 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0039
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
| 1 | infinity | 0.051 | air | stop |
| 2 | 1.542 | 0.437 | 1.50869 / 56 | element 1, asphere |
| 3 | -1.513 | 0.293 | air | asphere |
| 4 | 0.38 | 0.206 | 1.53105 / 55.5 | element 2, asphere |
| 5 | 0.412 | 0.5001958 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.735 | 0 | -1.887E+00 | 0 | 1.49E+01 | 0 | -7.046E+01 | 1.042E+03 |
| 3 | -2.216 | 0 | -4.273E+00 | 0 | 1.859E+01 | 0 | -8.361E+01 | -6.956E+01 |
| 4 | -2.276 | -3.611E-02 | 2.109E+00 | -9.78E+00 | -7.21E+00 | 3.868E+01 | -7.064E+01 | 0 |
| 5 | -1.2467 | 3.954E-01 | 2.529E+00 | -1.81E+01 | -6.025E+00 | 6.95E+01 | -6.2E+01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| Bf/D2 | paraxial focus from the last surface divided by the thickness of surface 3 |  | 1.71 |  | 0.01 | printed | Embodiment 2, table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the focal length, the F-number or the field. The focal length follows
  from the table. It is close to 1, so the table seems to be scaled to a focal length of 1 mm.
- The table prints a last distance of 0.516. The light comes together 0.500 mm behind the last face,
  and this agrees with the ratio Bf/D2 of table 9. The printed distance is longer by the shift of a
  cover glass, which the table does not list (about a third of its thickness).
- The formula of the patent has 1 - K c^2 r^2 under the root, so a sphere has K = 1. The conic
  constant here is one less.
- The table was read by an AI from the text of the patent and traced before it was taken.

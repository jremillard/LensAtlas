# Triplet with gradient glass for a document scanner, f = 43 mm, embodiment 19

- lens: US5680254A/embodiment-19
- source: US5680254A
- example: Embodiment 19
- type: scanner lens
- elements: 3
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: finite
- focal_length_mm: 43.0
- half_field_deg: 19.0
- magnification: -0.1102
- wavelength_um: 0.5461
- reading: AI

## Description

A lens that reads originals in a scanner or copier onto a row of sensors, at about one ninth of the
size. It is a triplet: positive, negative, positive. All three of its lenses are made of gradient
glass, whose index changes along the axis. From Ricoh.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at a distance of 428.016 from surface 1.
- Stop: not given. Use surface 5. No expected value depends on it.
- F-number 2.8 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Half field: 19.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.398 | 11 | gradient 1 |  |
| 2 | 39.476 | 2.729 | air |  |
| 3 | -39.374 | 1 | gradient 2 |  |
| 4 | 19.786 | 2.157 | air |  |
| 5 | 40.262 | 5.881 | gradient 3 |  |
| 6 | -38.913 | 34.59335 | air |  |

Materials are the index at the e line (0.5461 um), or a gradient glass of the table below. No Abbe
numbers are printed.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5461 | N00 | 1.8 |
| 1 | 0.5461 | N01 | -7.881E-03 |
| 1 | 0.5461 | N02 | 4.511E-04 |
| 1 | 0.5461 | N03 | -1.036E-04 |
| 2 | 0.5461 | N00 | 1.6413 |
| 2 | 0.5461 | N01 | 3.317E-02 |
| 2 | 0.5461 | N02 | -1.687E-03 |
| 2 | 0.5461 | N03 | -2.115E-03 |
| 3 | 0.5461 | N00 | 1.8 |
| 3 | 0.5461 | N01 | 3.724E-02 |
| 3 | 0.5461 | N02 | 2.635E-03 |
| 3 | 0.5461 | N03 | -3.352E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | heading of embodiment 19 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N3 of the second glass as 0.2115 x 10^-2. With -0.2115 x 10^-2, the sign that the
  other embodiments have, the focal length is right within 0.3 % and the path difference on the axis
  falls from 3.6 to 0.2 waves, so this is used.
- The line of the first gradient has no name in the patent. It is the one left over.
- The glass plate on which the original lies (3 mm, index 1.51872) and the cover glass of the sensor
  (1 mm, the same glass) are not in the table here, because the patent does not print their
  distances from the lens.
- The object distance is not printed. It is calculated from the printed magnification of 0.1102.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Triplet with gradient glass for a document scanner, f = 43 mm, embodiment 24

- lens: US5680254A/embodiment-24
- source: US5680254A
- example: Embodiment 24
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
glass, whose index changes with the distance from the axis or along it. From Ricoh.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with a column N0: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance
  from the axis. It does not change along the axis.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at a distance of 426.376 from surface 1.
- Stop: not given. Use surface 5. No expected value depends on it.
- F-number 2.8 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Half field: 19.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.383 | 11 | gradient 1 |  |
| 2 | 39.391 | 4.057 | air |  |
| 3 | -38.076 | 1 | gradient 2 |  |
| 4 | 21.178 | 1.623 | air |  |
| 5 | 37.974 | 6.939 | gradient 3 |  |
| 6 | -39.9 | 33.55765 | air |  |

Materials are the index at the e line (0.5461 um), or a gradient glass of the table below. No Abbe
numbers are printed.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5461 | 1.8 | -2.653E-04 | -3.286E-07 | -1.074E-09 |
| 2 | 0.5461 | 1.66621 | 2.731E-04 | -1.24E-06 | -1.296E-09 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 3 | 0.5461 | N00 | 1.8 |
| 3 | 0.5461 | N01 | 4.109E-02 |
| 3 | 0.5461 | N02 | 3.674E-03 |
| 3 | 0.5461 | N03 | -4.884E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | heading of embodiment 24 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the radius of surface 2 as 34.391, which makes the focal length 46.6 mm. With
  39.391 it is 43.01 mm; no other change of one digit gives this. So 39.391 is used.
- The patent prints "n_1 (x)" for the gradient of the third lens. The first lens has its own line,
  so the third is meant.
- The glass plate on which the original lies (3 mm, index 1.51872) and the cover glass of the sensor
  (1 mm, the same glass) are not in the table here, because the patent does not print their
  distances from the lens.
- The object distance is not printed. It is calculated from the printed magnification of 0.1102.
- The table was read by an AI from the text of the patent and traced before it was taken.

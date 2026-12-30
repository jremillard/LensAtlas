# Triplet with gradient glass for a document scanner, f = 43 mm, embodiment 20

- lens: US5680254A/embodiment-20
- source: US5680254A
- example: Embodiment 20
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

- Object at a distance of 428.598 from surface 1.
- Stop: not given. Use surface 5. No expected value depends on it.
- F-number 2.8 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Half field: 19.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.163 | 11 | gradient 1 |  |
| 2 | 37.716 | 3.45 | air |  |
| 3 | -33.616 | 1 | gradient 2 |  |
| 4 | 19.854 | 1.609 | air |  |
| 5 | 39.788 | 5.966 | gradient 3 |  |
| 6 | -34.915 | 34.87264 | air |  |

Materials are the index at the e line (0.5461 um), or a gradient glass of the table below. No Abbe
numbers are printed.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 3 | 0.5461 | 1.8 | -6.521E-04 | -2.624E-06 | -2.624E-08 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5461 | N00 | 1.8 |
| 1 | 0.5461 | N01 | -8.101E-03 |
| 1 | 0.5461 | N02 | 4.343E-04 |
| 1 | 0.5461 | N03 | -6.413E-05 |
| 2 | 0.5461 | N00 | 1.61992 |
| 2 | 0.5461 | N01 | 1.393E-02 |
| 2 | 0.5461 | N02 | -2.769E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.7 | printed | heading of embodiment 20 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N10 of the last lens as 0.6521 x 10^-3 without a minus sign. That makes the focal
  length 80 mm. Embodiments 16, 18, 22 and 25 all have about -0.6 x 10^-3, so the minus sign is
  added.
- The focal length calculated from the table is 43.23 mm. The patent prints the same round 43.0 mm
  for all 25 embodiments, so a small difference is no proof of a misprint, and nothing is changed.
- The glass plate on which the original lies (3 mm, index 1.51872) and the cover glass of the sensor
  (1 mm, the same glass) are not in the table here, because the patent does not print their
  distances from the lens.
- The object distance is not printed. It is calculated from the printed magnification of 0.1102.
- The table was read by an AI from the text of the patent and traced before it was taken.

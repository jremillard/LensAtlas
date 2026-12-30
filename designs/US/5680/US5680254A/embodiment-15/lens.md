# Triplet with gradient glass for a document scanner, f = 43 mm, embodiment 15

- lens: US5680254A/embodiment-15
- source: US5680254A
- example: Embodiment 15
- type: scanner lens
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 43.0
- half_field_deg: 19.0
- magnification: -0.1102
- wavelength_um: 0.5461
- reading: AI

## Description

A lens that reads originals in a scanner or copier onto a row of sensors, at about one ninth of the
size. It is a triplet: positive, negative, positive. Two of its lenses are made of gradient glass,
whose index changes along the axis. From Ricoh.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at a distance of 427.521 from surface 1.
- Stop: not given. Use surface 5. No expected value depends on it.
- F-number 2.8 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Half field: 19.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.239 | 10 | 1.88814 |  |
| 2 | 34.521 | 2.86 | air |  |
| 3 | -36.835 | 1 | gradient 1 |  |
| 4 | 21.214 | 2.346 | air |  |
| 5 | 41.71 | 5.198 | gradient 2 |  |
| 6 | -34.498 | 35.03913 | air |  |

Materials are the index at the e line (0.5461 um), or a gradient glass of the table below. No Abbe
numbers are printed.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5461 | N00 | 1.61312 |
| 1 | 0.5461 | N01 | 8.235E-02 |
| 1 | 0.5461 | N02 | 2.007E-03 |
| 1 | 0.5461 | N03 | -4.067E-03 |
| 2 | 0.5461 | N00 | 1.8 |
| 2 | 0.5461 | N01 | 3.314E-02 |
| 2 | 0.5461 | N02 | 1.775E-03 |
| 2 | 0.5461 | N03 | -4.221E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | heading of embodiment 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N1 of the first gradient glass (the negative lens) as -0.8235 x 10^-1, which
  makes the focal length 36.2 mm. Without the minus sign, as in embodiments 13 and 16, it is 43.00
  mm and the light comes together, so this is used.
- The glass plate on which the original lies (3 mm, index 1.51872) and the cover glass of the sensor
  (1 mm, the same glass) are not in the table here, because the patent does not print their
  distances from the lens.
- The object distance is not printed. It is calculated from the printed magnification of 0.1102.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Projection television lens with a thin correction lens, 6 lenses, f = 111.6 mm

- lens: US4900139A/table-11
- source: US4900139A
- example: Table XI, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 111.6
- f_number: 1.4
- half_field_deg: 34.0
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens for a projection television, by U.S. Precision Lens. It throws the picture of a small,
very bright picture tube onto a large screen; a set has three of them, for red, green and blue. Most
lenses are plastic with aspheric surfaces. One strong glass lens carries most of the power, so that
warmth hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 5.05 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.333 | 9 | 1.491 / 57.2 | asphere |
| 2 | -14321.009 | 20.1 | air | asphere |
| 3 | -600.536 | 6 | 1.785 / 25.7 |  |
| 4 | 132.672 | 0.08 | air |  |
| 5 | 134.262 | 15.35 | 1.589 / 61.3 |  |
| 6 | -132.733 | 0.2 | air |  |
| 7 | 171.218 | 7 | 1.491 / 57.2 | asphere |
| 8 | 100.514 | 1.2 | air | asphere |
| 9 | 111.209 | 19.45 | 1.589 / 61.3 |  |
| 10 | -142.661 | 55.75 | air |  |
| 11 | -68.468 | 4 | 1.491 / 57.2 | asphere |
| 12 | 269.671 | 18.73483 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.964E-07 | -4.344E-10 | -1.037E-13 | 1.695E-17 | 1.831E-20 | 2.021E-24 |
| 2 | 0 | -3.034E-07 | -3.497E-10 | -3.718E-14 | -1.261E-17 | 2.801E-20 | -1.241E-24 |
| 7 | 0 | 6.027E-07 | -1.651E-11 | 5.166E-15 | -6.497E-18 | 6.405E-22 | -7.613E-25 |
| 8 | 0 | 1.13E-07 | 3.713E-13 | -1.677E-14 | -8.127E-19 | 6.405E-22 | -9.106E-25 |
| 11 | 0 | -3.187E-06 | 2.489E-10 | -2.606E-13 | 1.321E-16 | 7.036E-20 | -4.831E-23 |
| 12 | 0 | -8.632E-07 | 1.616E-10 | -1.755E-14 | 2.955E-18 | 1.63E-22 | -1.388E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 111.6 | mm | 0.446 | printed | Table XI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 111.7 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.

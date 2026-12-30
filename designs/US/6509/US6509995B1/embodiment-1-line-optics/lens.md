# Line-focus optics of a laser scanner, made to stay sharp when warm

- lens: US6509995B1/embodiment-1-line-optics
- source: US6509995B1
- example: First embodiment, correction lenses 3a and 3b, in text.md
- type: laser beam shaper
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.655
- reading: AI

## Description

Two lenses that focus the parallel laser beam to a line on the turning mirror of a laser scanner, by
Ricoh. The first is negative and made of plastic: when it warms up, its change makes good for the
change of the plastic scanning lenses behind the mirror. Along the line the two lenses have no power
together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 655 nm, the wavelength of the laser.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given in the text.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -100.9, x: -17.76 | 3 | 1.52716 | plastic, 3a |
| 2 | sphere | infinity | 1 | air |  |
| 3 | toroid | y: 100, x: 15 | 3 | 1.514332 | glass (BK7), 3b |
| 4 | sphere | infinity | 140.64 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length across the scan line (x) |  | 131 | mm | 0.524 | printed | data of First embodiment, correction lenses 3a and 3b, in text.md |
| bf_x | paraxial image across the scan line (x) from the last surface, the turning mirror |  | 140.64 | mm | 0.563 | printed | data of First embodiment, correction lenses 3a and 3b, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms of surface 1 are left out here: the patent gives them for its general toroid
  formula, with the terms B2 = -2.9712E-05, B4 = -8.5101E-07, B6 = 4.1938E-09, C0 = 1.8861, C1 =
  4.5792E-02, C3 = -5.6507E-04, I0 = -3.0182E-05, I1 = -9.6650E-07, I3 = 1.2955E-08, K0 =
  -1.4683E-06, K1 = 4.9604E-08, K3 = 1.2755E-08. They matter only away from the axis.
- The two scanning lenses of this embodiment are those of US6417509B1/scanning-lens, where the
  numbers have more digits.
- The table was read by an AI from the text of the patent and traced before it was taken.

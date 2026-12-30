# Solid plastic relay for endoscopes, TPX and polycarbonate, F/6.5

- lens: US5701200A/second-alternative
- source: US5701200A
- example: Second alternative embodiment, in text.md
- type: relay lens
- elements: 16
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- f_number: 6.5
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A relay that carries the picture along the tube of a stiff endoscope without a single air space, by
Symbiosis. It is a rod of molded TPX and polycarbonate lenses, and the optical cement between them
forms lenses too. One portion of 16 lenses is given here. It turns the picture over once. An
endoscope uses three. From the patent "Monolithic relay lens system particularly suited for use in
an endoscope".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.175 from surface 1, in a medium 1.586 / 30.3.
- Stop: 2.175 behind surface 8, the middle of the space.
- F-number 6.5 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane: in the middle of the last lens, as the text says.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.713 | 4.735 | 1.548 / 43.8 | cement, asphere |
| 2 | -3.761 | 7.016 | 1.466 / 56.6 | TPX, asphere |
| 3 | 3.761 | 4.735 | 1.548 / 43.8 | cement, asphere |
| 4 | -16.713 | 4.35 | 1.586 / 30.3 | polycarbonate, asphere |
| 5 | 16.713 | 4.735 | 1.548 / 43.8 | cement, asphere |
| 6 | -3.761 | 7.016 | 1.466 / 56.6 | TPX, asphere |
| 7 | 3.761 | 4.735 | 1.548 / 43.8 | cement, asphere |
| 8 | -16.713 | 4.35 | 1.586 / 30.3 | polycarbonate, asphere |
| 9 | 16.713 | 4.735 | 1.548 / 43.8 | cement, asphere |
| 10 | -3.761 | 7.016 | 1.466 / 56.6 | TPX, asphere |
| 11 | 3.761 | 4.735 | 1.548 / 43.8 | cement, asphere |
| 12 | -16.713 | 4.35 | 1.586 / 30.3 | polycarbonate, asphere |
| 13 | 16.713 | 4.735 | 1.548 / 43.8 | cement, asphere |
| 14 | -3.761 | 7.016 | 1.466 / 56.6 | TPX, asphere |
| 15 | 3.761 | 4.735 | 1.548 / 43.8 | cement, asphere |
| 16 | -16.713 | 2.175 | 1.586 / 30.3 | polycarbonate, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -21.023 |
| 2 | -1.002 |
| 3 | -1.002 |
| 4 | -21.023 |
| 5 | -21.023 |
| 6 | -1.002 |
| 7 | -1.002 |
| 8 | -21.023 |
| 9 | -21.023 |
| 10 | -1.002 |
| 11 | -1.002 |
| 12 | -21.023 |
| 13 | -21.023 |
| 14 | -1.002 |
| 15 | -1.002 |
| 16 | -21.023 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.02 | printed | text: each portion turns the image over; the four groups are symmetrical |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints one group of four lenses. The portion has four such groups in a row. The first
  picture lies in the middle of a polycarbonate lens and the second one in the middle of the last
  lens, as the text says.
- With the printed indexes, which have three decimals, the paraxial picture lies 7.61 mm behind the
  last surface. The middle of the lens is at 2.175 mm. The refraction at the cement is very weak, so
  the third decimal of the index moves the picture by millimeters.
- The F-number is that of the light inside the relay.
- The patent prints k4 = -1.047 here. That is k4 of the other two or nearly so. The group is
  symmetrical (r4 = -r1, k3 = k2), so k4 = k1 = -21.023 is taken.
- Stop: the relay has no diaphragm of its own. The text says that images of the pupil lie inside
  lenses along the relay, where the bundle of rays is widest. In this symmetric portion that is
  the middle, halfway between the two pictures.
- The table was read by an AI from the text of the patent and traced before it was taken.

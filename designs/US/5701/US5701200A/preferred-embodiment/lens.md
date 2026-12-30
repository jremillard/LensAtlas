# Solid plastic relay for endoscopes, polycarbonate and acrylic, F/7.14

- lens: US5701200A/preferred-embodiment
- source: US5701200A
- example: Preferred embodiment, in text.md
- type: relay lens
- elements: 16
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- f_number: 7.14
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A relay that carries the picture along the tube of a stiff endoscope without a single air space, by
Symbiosis. It is a rod of molded polycarbonate and acrylic lenses, and the optical cement between
them forms lenses too. One portion of 16 lenses is given here. It turns the picture over once. An
endoscope uses three. From the patent "Monolithic relay lens system particularly suited for use in
an endoscope".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3.4 from surface 1, in a medium 1.49 / 57.2.
- Stop: 3.4 behind surface 8, the middle of the space.
- F-number 7.14 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane: in the middle of the last lens, as the text says.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.02 | 4.538 | 1.548 / 43.8 | cement, asphere |
| 2 | -3.798 | 8.477 | 1.585 / 30.3 | polycarbonate, asphere |
| 3 | 3.798 | 4.538 | 1.548 / 43.8 | cement, asphere |
| 4 | -2.02 | 6.8 | 1.49 / 57.2 | acrylic, asphere |
| 5 | 2.02 | 4.538 | 1.548 / 43.8 | cement, asphere |
| 6 | -3.798 | 8.477 | 1.585 / 30.3 | polycarbonate, asphere |
| 7 | 3.798 | 4.538 | 1.548 / 43.8 | cement, asphere |
| 8 | -2.02 | 6.8 | 1.49 / 57.2 | acrylic, asphere |
| 9 | 2.02 | 4.538 | 1.548 / 43.8 | cement, asphere |
| 10 | -3.798 | 8.477 | 1.585 / 30.3 | polycarbonate, asphere |
| 11 | 3.798 | 4.538 | 1.548 / 43.8 | cement, asphere |
| 12 | -2.02 | 6.8 | 1.49 / 57.2 | acrylic, asphere |
| 13 | 2.02 | 4.538 | 1.548 / 43.8 | cement, asphere |
| 14 | -3.798 | 8.477 | 1.585 / 30.3 | polycarbonate, asphere |
| 15 | 3.798 | 4.538 | 1.548 / 43.8 | cement, asphere |
| 16 | -2.02 | 3.4 | 1.49 / 57.2 | acrylic, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -1.061 |
| 2 | -2.405 |
| 3 | -2.405 |
| 4 | -1.061 |
| 5 | -1.061 |
| 6 | -2.405 |
| 7 | -2.405 |
| 8 | -1.061 |
| 9 | -1.061 |
| 10 | -2.405 |
| 11 | -2.405 |
| 12 | -1.061 |
| 13 | -1.061 |
| 14 | -2.405 |
| 15 | -2.405 |
| 16 | -1.061 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.02 | printed | text: each portion turns the image over; the four groups are symmetrical |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints one group of four lenses. The portion has four such groups in a row. The first
  picture lies in the middle of a acrylic lens and the second one in the middle of the last lens, as
  the text says.
- With the printed indexes, which have three decimals, the paraxial picture lies 1.65 mm behind the
  last surface. The middle of the lens is at 3.4 mm. The refraction at the cement is very weak, so
  the third decimal of the index moves the picture by millimeters.
- The F-number is that of the light inside the relay.
- Stop: the relay has no diaphragm of its own. The text says that images of the pupil lie inside
  lenses along the relay, where the bundle of rays is widest. In this symmetric portion that is
  the middle, halfway between the two pictures.
- The table was read by an AI from the text of the patent and traced before it was taken.

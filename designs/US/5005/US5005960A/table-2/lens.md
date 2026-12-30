# Relay lens for endoscopes, two rods of glass, embodiment 2

- lens: US5005960A/table-2
- source: US5005960A
- example: Table 2, in text.md
- type: relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens that hands the picture on through the long tube of an endoscope, at its natural size.
Two long rods of glass with hollow inner ends are each cemented to a lens. In the middle the two
halves touch, so no spacers are needed and the light has more room.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2.8623 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.1.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.38 | 25.95 | 1.74 / 28.2 |  |
| 2 | 7.6 | 3.1 | 1.70 / 38.6 |  |
| 3 | -13 | 0 | air |  |
| 4 | 13 | 3.1 | 1.70 / 38.6 |  |
| 5 | -7.6 | 25.95 | 1.74 / 28.2 |  |
| 6 | -12.38 | 2.8623 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text, symmetrical relay lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object and image distance: not printed. The distance used here makes the light parallel in the
  middle, so the magnification is -1 and the stop lies in the plane of symmetry.
- With it the length from object to image is 63.8 mm. All four tables give 63.6 to 63.8 mm, so they
  are made for the same tube, which speaks for the numbers.
- Stop: the text names the plane of symmetry. In the table it lies between surfaces 3 and 4, which
  touch.
- Aperture: not given in the text. 0.1 is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.

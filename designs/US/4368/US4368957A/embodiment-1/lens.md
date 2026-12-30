# Disc objective for an argon laser, NA 0.75

- lens: US4368957A/embodiment-1
- source: US4368957A
- example: Embodiment 1
- type: optical disc lens or collimator
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.75
- wavelength_um: 0.488
- reading: AI

## Description

An objective for reading and writing optical discs with several lines of an argon laser. It has five
lenses, two of them cemented, all with simple spherical surfaces, and a large numerical aperture of
0.75. The light is focused through the plastic layer of the disc, which is part of the table. From
Discovision Associates.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 488 nm.

## System

- Object at a distance of 140 from surface 1. Not printed, see the notes.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.75.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.7044 | 3.6079 | 1.522241972243136 |  |
| 2 | -15.0488 | 1.8101 | air |  |
| 3 | -11.9675 | 1.5351 | 1.7741863477262751 |  |
| 4 | -38.3523 | 1.7724 | air |  |
| 5 | 10.1568 | 4.4491 | 1.50289 |  |
| 6 | -14.1338 | 2.7381 | 1.7741863477262751 | cemented |
| 7 | -38.4148 | 2.1824 | air |  |
| 8 | 4.8765 | 3.7852 | 1.75549 |  |
| 9 | 7.8559 | 1.8934 | air | working distance |
| 10 | infinity | 1.2 | 1.4977 | plastic layer of the disc |

Materials are the index alone. In order: BK7, SF4, BK10, SF4, LaFN2 and plastic.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the image |  | 1.2 | mm | 0.006 | printed | thickness of the plastic layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say how far away the light source is. With parallel light the focus is 0.35 mm
  behind the front of the plastic layer, not at its far side. With a source at 140 mm the focus
  falls on the far side in both embodiments, and the path difference is smallest near this distance.
  So 140 mm is taken.
- The patent prints the names of the Schott glasses. The indexes at 488 nm are the catalog values.
- Clear apertures are printed: 13.46 and 13.34, 12.00 and 12.38, 12.40 and 11.90, 11.90 and 11.01,
  7.87 and 4.86 mm for the two faces of lenses 1 to 5.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Relay for a rigid endoscope, 1:1, symmetric, with rod lenses

- lens: US5461509A/table-3
- source: US5461509A
- example: Table 3 (FIG. 5), in text.md
- type: relay
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A relay that carries the picture through the tube of a rigid endoscope. Its field lenses near the
intermediate pictures have a positive lens of high index and a negative lens of low index, which
flattens the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2.584654 from surface 1.
- Stop: 5.6 behind surface 7, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.1 | 0.9 | 1.81 / 25 |  |
| 2 | -3.6 | 0.7 | 1.57 / 56 |  |
| 3 | infinity | 19.5 | 1.55 / 64 |  |
| 4 | infinity | 0.6 | 1.53 / 65 |  |
| 5 | 9.9 | 0.6 | 1.85 / 32 |  |
| 6 | 3 | 1 | 1.835 / 43 |  |
| 7 | -27.3 | 11.2 | air |  |
| 8 | 27.3 | 1 | 1.835 / 43 |  |
| 9 | -3 | 0.6 | 1.85 / 32 |  |
| 10 | -9.9 | 0.6 | 1.53 / 65 |  |
| 11 | infinity | 19.5 | 1.55 / 64 |  |
| 12 | infinity | 0.7 | 1.57 / 56 |  |
| 13 | 3.6 | 0.9 | 1.81 / 25 |  |
| 14 | 32.1 | 2.584654 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_FLD | focal length of the field lens, surfaces 1 to 3 |  | 23.658 | mm | 0.0946 | printed | F(FLD) below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints neither the object distance nor the aperture. The object distance is calculated:
  it is the one with the magnification -1, where object and image have the same distance.
- The stop is taken in the middle, because the system is symmetric.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Relay for a rigid endoscope, 1:1, symmetric, with rod lenses

- lens: US5461509A/table-2
- source: US5461509A
- example: Table 2 (FIG. 4), in text.md
- type: relay
- elements: 10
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

- Object at a distance of 2.053751 from surface 1.
- Stop: 2.45 behind surface 6, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.8 | 1 | 1.82 / 44 |  |
| 2 | -4.1 | 0.6 | 1.47 / 66 |  |
| 3 | infinity | 24 | 1.58 / 41 |  |
| 4 | infinity | 0.8 | 1.59 / 49 |  |
| 5 | -5.7 | 0.6 | 1.74 / 28 |  |
| 6 | -9.7 | 4.9 | air |  |
| 7 | 9.7 | 0.6 | 1.74 / 28 |  |
| 8 | 5.7 | 0.8 | 1.59 / 49 |  |
| 9 | infinity | 24 | 1.58 / 41 |  |
| 10 | infinity | 0.6 | 1.47 / 66 |  |
| 11 | 4.1 | 1 | 1.82 / 44 |  |
| 12 | 22.8 | 2.053751 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_FLD | focal length of the field lens, surfaces 1 to 3 |  | 19.574 | mm | 0.0783 | printed | F(FLD) below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints neither the object distance nor the aperture. The object distance is calculated:
  it is the one with the magnification -1, where object and image have the same distance.
- The stop is taken in the middle, because the system is symmetric.
- The table was read by an AI from the text of the patent and traced before it was taken.

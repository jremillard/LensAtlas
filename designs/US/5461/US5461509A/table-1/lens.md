# Relay for a rigid endoscope, 1:1, symmetric, without rod lenses

- lens: US5461509A/table-1
- source: US5461509A
- example: Table 1 (FIG. 3), in text.md
- type: relay
- elements: 8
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

- Object at a distance of 2.698972 from surface 1.
- Stop: 6.15 behind surface 6, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.39 | 0.6 | 1.53 / 49 |  |
| 2 | -83.7 | 1 | 1.79 / 50 |  |
| 3 | -6.89 | 19.5 | air |  |
| 4 | 17.18 | 0.6 | 1.71 / 30 |  |
| 5 | 7.3 | 1 | 1.59 / 51 |  |
| 6 | -37.01 | 12.3 | air |  |
| 7 | 37.01 | 1 | 1.59 / 51 |  |
| 8 | -7.3 | 0.6 | 1.71 / 30 |  |
| 9 | -17.18 | 19.5 | air |  |
| 10 | 6.89 | 1 | 1.79 / 50 |  |
| 11 | 83.7 | 0.6 | 1.53 / 49 |  |
| 12 | 6.39 | 2.698972 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_FLD | focal length of the field lens, surfaces 1 to 3 |  | 26.485 | mm | 0.106 | printed | F(FLD) below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints neither the object distance nor the aperture. The object distance is calculated:
  it is the one with the magnification -1, where object and image have the same distance.
- The stop is taken in the middle, because the system is symmetric.
- The table was read by an AI from the text of the patent and traced before it was taken.

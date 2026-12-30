# Laser diode collimator, 3 elements, 10 mm

- lens: US5307208A/second-embodiment
- source: US5307208A
- example: second TABLE in text.md
- type: laser diode collimator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Rodenstock that makes the light of a laser diode parallel, with a window of the diode in
front. Three spherical elements. In the patent two cylindrical lenses follow, whose distance is
changed to correct the astigmatism of the diode.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.51 / 60.4 | window of the laser diode |
| 2 | infinity | 4.8 | air |  |
| 3 | -19.61 | 2.2 | 1.66 / 35.8 | element 1 |
| 4 | -6.98 | 0.6 | air |  |
| 5 | 55.08 | 1.3 | 1.65 / 33.9 | element 2 |
| 6 | 18.85 | 0.3 | air |  |
| 7 | 428.15 | 1.8 | 1.69 / 54.7 | element 3 |
| 8 | -11.07 | 1267.134 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.1 | printed | second TABLE in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the table for a focal length "normed to 10 mm" (in use about 9 mm), with indices
  of two decimals. The calculated focal length is 9.91 mm.
- Behind this collimator the patent has two cylindrical lenses that can be moved apart or together,
  to take away the astigmatism of the laser diode. They are not in the table here: surface 9, radius
  -15.14, 1.1 behind surface 8, thickness 1.7, index 1.78; surface 10, radius 9.12; 7.8 of air;
  surface 11, flat, thickness 2.2, index 1.69; surface 12, radius -11.35. All three curves act in
  one direction only. In that direction they widen the beam and leave it nearly parallel.
- The light-emitting surface of the diode lies 2.0 in front of the window (surface 1). The light
  leaves nearly parallel (the image is more than 1 m away).
- The first embodiment is not filed: the patent prints no number that a calculation could give.
- The table was read by an AI from the text of the patent and traced before it was taken.

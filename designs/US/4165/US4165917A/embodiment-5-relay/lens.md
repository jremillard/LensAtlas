# Relay lens, 4 elements, 6737.1 mm

- lens: US4165917A/embodiment-5-relay
- source: US4165917A
- example: Embodiment 5 (relay lens) in text.md
- type: relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6737.1
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Olympus Optical Co., Ltd. from the patent "Objective for endoscopes". It has 4
elements with spherical surfaces only. The focal length is 6737.1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 3.99793 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: object heights up to 2.6499.
- Image plane: the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.431 | 50.31 | 1.62004 / 36.25 | element 1 |
| 2 | infinity | 2.58 | air |  |
| 3 | 15.72 | 1 | 1.80801 / 40.75 | element 2 |
| 4 | 7.152 | 3 | 1.6516 / 58.52 | element 3 |
| 5 | -28.266 | 1.8 | air |  |
| 6 | infinity | 50.31 | 1.62004 / 36.25 | element 4 |
| 7 | -21.431 | 3.99792 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| img | paraxial image from the last surface |  | 3.998 | mm | 0.01 | printed | length of one relay of Embodiment 5 in text.md, less the lens, halved |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table numbers the surfaces 20 to 26.
- The patent prints 116.996 mm for the length of one relay. The object is put at the place where
  object and image are equally far from the lens; they are then 116.996 mm apart, as printed. The
  magnification is -1.0001.
- The relay is nearly afocal, so its focal length says little.
- The table was read by an AI from the text of the patent and traced before it was taken.

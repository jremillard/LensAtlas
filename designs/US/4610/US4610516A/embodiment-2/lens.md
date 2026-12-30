# Photographic lens for endoscopes, 4 elements, 45.308 mm

- lens: US4610516A/embodiment-2
- source: US4610516A
- example: Embodiment 2 in text.md
- type: photographic lens for endoscopes
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 45.308
- magnification: -0.046
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens for endoscopes by Olympus Optical Co., Ltd. from the patent "Photographic lens
system for endoscopes". It has 4 elements with spherical surfaces only. The focal length is 45.308
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1008.443 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.0023.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.51633 / 64.15 |  |
| 2 | infinity | 7.8 | air |  |
| 3 | 22.5328 | 2.5 | 1.8061 / 40.95 | element 1 |
| 4 | 223.065 | 1.5351 | air |  |
| 5 | -14.3327 | 0.7 | 1.64769 / 33.8 | element 2 |
| 6 | 50.1736 | 0.8 | 1.60729 / 49.19 | element 3 |
| 7 | 13.7584 | 2.7702 | air |  |
| 8 | 39.213 | 3 | 1.58913 / 60.97 | element 4 |
| 9 | -11.7492 | 12.4047 | air |  |
| 10 | infinity | 14 | 1.51633 / 64.15 |  |
| 11 | infinity | 30.67143 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.308 | mm | 0.181 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens stands behind the eyepiece of an endoscope: eyepiece-2 of this patent.
- The object distance is calculated from the printed magnification.
- The printed Petzval sum PS = 0.164 is for f = 1; the table gives 0.1641.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Photographic lens for endoscopes, 3 elements, 48.283 mm

- lens: US4610516A/embodiment-3
- source: US4610516A
- example: Embodiment 3 in text.md
- type: photographic lens for endoscopes
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 48.283
- magnification: -0.05
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens for endoscopes by Olympus Optical Co., Ltd. from the patent "Photographic lens
system for endoscopes". It has 3 elements with spherical surfaces only. The focal length is 48.283
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 998.942 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.0026.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.51633 / 64.15 |  |
| 2 | infinity | 4.4451 | air |  |
| 3 | 17.8279 | 2.5 | 1.8061 / 40.95 | element 1 |
| 4 | 152.9169 | 2.5351 | air |  |
| 5 | -16.0188 | 1.5 | 1.64769 / 33.8 | element 2 |
| 6 | 16.2539 | 2.7702 | air |  |
| 7 | infinity | 3 | 1.58913 / 60.97 | element 3 |
| 8 | -11.8785 | 12.4047 | air |  |
| 9 | infinity | 14 | 1.51633 / 64.15 |  |
| 10 | infinity | 26.77683 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.283 | mm | 0.193 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens stands behind the eyepiece of an endoscope: eyepiece-1 of this patent.
- The object distance is calculated from the printed magnification.
- The printed Petzval sum PS = 0.222 is for f = 1; the table gives 0.2222.
- The table was read by an AI from the text of the patent and traced before it was taken.

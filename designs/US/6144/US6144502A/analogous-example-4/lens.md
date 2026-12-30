# Reflex viewfinder eyepiece with adjustable diopter, 4 elements

- lens: US6144502A/analogous-example-4
- source: US6144502A
- example: Analogous example 4 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a single-lens reflex camera by Canon: the eye looks through a condenser lens, the
pentaprism and two plastic lenses at the focusing screen. The front lens moves to suit the eye. The
patent gives it as a comparison without diffractive grooves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 7 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d4 | d6 |
|---|---|---|
| 1 | 4.5 | 4.5 |
| 2 | 8 | 1 |
| 3 | 1 | 8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.5 | 1.49171 / 57.4 | element 1 |
| 2 | -70 | 1 | air |  |
| 3 | infinity | 80 | 1.51633 / 64.2 | plate or prism, drawn straight |
| 4 | infinity | d4 | air |  |
| 5 | 68.055 | 1.2 | 1.49171 / 57.4 | element 2 |
| 6 | 24.081 | d6 | air |  |
| 7 | 25.622 | 4 | 1.49171 / 57.4 | element 3 |
| 8 | -88.075 | 20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| convergence_1 | convergence of the light at the eye, for an object on surface 1 | paraxial, position 1 | -1 | 1/m | 0.2 | printed | Analogous example 4 in text.md, diopter |
| convergence_2 | convergence of the light at the eye, for an object on surface 1 | paraxial, position 2 | -2.5 | 1/m | 0.2 | printed | Analogous example 4 in text.md, diopter |
| convergence_3 | convergence of the light at the eye, for an object on surface 1 | paraxial, position 3 | 0.5 | 1/m | 0.2 | printed | Analogous example 4 in text.md, diopter |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the focusing screen, taken to be on surface 1, the flat side of the condenser lens. The
  printed diopters follow from that: calculated -1.07, -2.65, 0.40 diopters.
- The pentaprism is drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.

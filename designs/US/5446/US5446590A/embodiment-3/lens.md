# Camera finder eyepiece with adjustable focus, 4 elements, 73.765 mm

- lens: US5446590A/embodiment-3
- source: US5446590A
- example: Embodiment 3 in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a single-lens reflex camera by Olympus Optical Co., Ltd.: a condenser, a pentaprism
(drawn straight) and three lenses that move to fit the eye of the user.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2.8 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d4 | d6 | d8 |
|---|---|---|---|
| 1 | 1.19 | 0.5 | 6.07 |
| 2 | 0.43 | 3.17 | 4.16 |
| 3 | 0.4 | 6.08 | 1.28 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7.1 | 1.6516 / 58.5 | element 1 |
| 2 | -60 | 1.5 | air |  |
| 3 | infinity | 95.7 | 1.5163 / 65.3 | plate or prism, drawn straight |
| 4 | infinity | d4 | air |  |
| 5 | 166.801 | 1.03 | 1.7555 / 25.1 | element 2 |
| 6 | 34.459 | d6 | air |  |
| 7 | 36.637 | 4 | 1.883 / 40.8 | element 3 |
| 8 | -77.194 | d8 | air |  |
| 9 | -57.653 | 1.09 | 1.8052 / 25.4 | element 4 |
| 10 | -148.583 | 21.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| diopters_1 | vergence of the light at the eye for an object on the focusing screen | position 1 | -3 | 1/m | 0.15 | printed | text.md |
| diopters_2 | vergence of the light at the eye for an object on the focusing screen | position 2 | -1 | 1/m | 0.15 | printed | text.md |
| diopters_3 | vergence of the light at the eye for an object on the focusing screen | position 3 | 1 | 1/m | 0.15 | printed | text.md |
| f_2 | focal length | position 2 | 73.765 | mm | 0.03 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the eye to the focusing screen. Here the light runs the natural
  way, from the screen to the eye: the order is reversed and the signs of the radii are changed.
- Calculated for an object on the focusing screen: the light reaches the eye with -2.99, -1.00,
  +0.99 diopters. The patent prints -3, -1, +1.
- The patent does not print where the focusing screen stands. With the picture 2.8 mm in front of
  surface 1 the middle position gives the printed -1 diopter, and the other two then follow within
  0.1 diopter.
- The last thickness is the distance to the eye point for -1 diopter; for -3 and +1 diopters the
  patent prints 20 and 23 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

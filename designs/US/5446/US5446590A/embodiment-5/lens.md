# Camera finder eyepiece with adjustable focus, 4 elements, 71.83 mm

- lens: US5446590A/embodiment-5
- source: US5446590A
- example: Embodiment 5 in text.md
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

- Object at a distance of 1.63 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d4 | d6 | d8 |
|---|---|---|---|
| 1 | 2.44 | 0.5 | 3.91 |
| 2 | 0.46 | 3.25 | 3.14 |
| 3 | 0.33 | 6.02 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7.1 | 1.6516 / 58.5 | element 1 |
| 2 | -55 | 1.5 | air |  |
| 3 | infinity | 92 | 1.5163 / 65.3 | plate or prism, drawn straight |
| 4 | infinity | d4 | air |  |
| 5 | 133.742 | 1.09 | 1.8052 / 25.4 | element 2 |
| 6 | 33.21 | d6 | air |  |
| 7 | 36.314 | 3.91 | 1.883 / 40.8 | element 3 |
| 8 | -74.239 | d8 | air |  |
| 9 | -67.553 | 1.06 | 1.7472 / 25.7 | element 4 |
| 10 | -236.904 | 21.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| diopters_1 | vergence of the light at the eye for an object on the focusing screen | position 1 | -3 | 1/m | 0.15 | printed | text.md |
| diopters_2 | vergence of the light at the eye for an object on the focusing screen | position 2 | -1 | 1/m | 0.15 | printed | text.md |
| diopters_3 | vergence of the light at the eye for an object on the focusing screen | position 3 | 1 | 1/m | 0.15 | printed | text.md |
| f_2 | focal length | position 2 | 71.83 | mm | 0.4 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the eye to the focusing screen. Here the light runs the natural
  way, from the screen to the eye: the order is reversed and the signs of the radii are changed.
- Calculated for an object on the focusing screen: the light reaches the eye with -3.03, -1.00,
  +1.07 diopters. The patent prints -3, -1, +1.
- The patent does not print where the focusing screen stands. With the picture 1.63 mm in front of
  surface 1 the middle position gives the printed -1 diopter, and the other two then follow within
  0.1 diopter.
- The last thickness is the distance to the eye point for -1 diopter; for -3 and +1 diopters the
  patent prints 20 and 23 mm.
- The printed focal length, 71.830 mm, is also that of embodiment 2 and may be a copy; the table
  gives 71.51 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

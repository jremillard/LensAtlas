# Camera finder eyepiece with adjustable focus, 4 elements, 67.097 mm

- lens: US5659427A/example-4
- source: US5659427A
- example: Example 4 in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.67 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d4 | d8 |
|---|---|---|
| 1 | 3.603 | 0.28 |
| 2 | 2.866 | 1.017 |
| 3 | 0.69 | 3.193 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.8589 | 80.087 | 1.5254 / 56.25 | element 1, asphere |
| 2 | infinity | 1.5 | air |  |
| 3 | -41.6869 | 1.266 | 1.72825 / 28.46 | element 2 |
| 4 | 76.7085 | d4 | air |  |
| 5 | 81.6048 | 2.766 | 1.713 / 53.84 | element 3 |
| 6 | -71.5895 | 0.434 | air |  |
| 7 | 48.7911 | 2.304 | 1.713 / 53.84 | element 4 |
| 8 | -161.8529 | d8 | air |  |
| 9 | infinity | 0.848 | 1.51633 / 64.15 | plate or prism, drawn straight |
| 10 | infinity | 18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4.0706E-06 | -1.5046E-08 | -5.3401E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| diopters_1 | vergence of the light at the eye for an object on the focusing screen | position 1 | 1 | 1/m | 0.05 | printed | text.md |
| diopters_2 | vergence of the light at the eye for an object on the focusing screen | position 2 | 0 | 1/m | 0.05 | printed | text.md |
| diopters_3 | vergence of the light at the eye for an object on the focusing screen | position 3 | -3 | 1/m | 0.05 | printed | text.md |
| f_2 | focal length | position 2 | 67.097 | mm | 0.03 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the eye to the focusing screen. Here the light runs the natural
  way, from the screen to the eye: the order is reversed and the signs of the radii are changed.
- Calculated for an object on the focusing screen: the light reaches the eye with +1.00, +0.00,
  -3.00 diopters. The patent prints +1, +0, -3.
- The first distance is that from the focusing screen to surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.

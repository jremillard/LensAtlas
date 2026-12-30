# Viewfinder with an eyepiece that tilts, relay lens, 0.5 times

- lens: US5557458A/embodiment-3
- source: US5557458A
- example: Data 3 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus for a camera held at eye level or at the waist: a relay lens carries the
picture over two mirrors, one of which turns, to an eyepiece that tilts from 0 to 90 degrees. It has
6 elements and shows the scene half as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.7852 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -8.7808 | 9.5644 | air |  |
| 3 | 7.9924 | 4.3255 | 1.49241 / 57.66 | element 2 |
| 4 | 31.4555 | 52.0044 | air |  |
| 5 | 38.8011 | 4.118 | 1.7859 / 44.18 | element 3 |
| 6 | -10.8596 | 1.7011 | 1.84666 / 23.88 | element 4 |
| 7 | -35.6745 | 0.9906 | air |  |
| 8 | infinity | 38.9986 | 1.49241 / 57.66 | element 5, asphere |
| 9 | infinity | 39.4997 | air |  |
| 10 | -50.1465 | 2.9904 | 1.49241 / 57.66 | element 6 |
| 11 | -13.6757 | 10.7207 | air |  |
| 12 | 17.0007 | 4.4546 | 1.49241 / 57.66 | element 7 |
| 13 | 86.0564 | 19.3593 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.1177E-04 | -9.1324E-06 | 1.1571E-06 |
| 8 | 0 | -1.5051E-05 | 6.6766E-07 | -2.0397E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| front | focal length of surfaces 5 to 9 |  | 26.9 | mm | 0.135 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.492; the light reaches the eye with -0.50
  diopters.
- The patent prints only the ratio d_re / f_r = 2.44, the optical path behind the relay lens divided
  by its focal length. From it follows the focal length of the relay lens, 26.9 mm, the expected
  value here.
- The two pictures inside are turned over twice, so the view is upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The entrance surface of the prism is flat at the center but aspheric. The space d_re counts the
  prism with its length divided by the index.
- The table was read by an AI from the text of the patent and traced before it was taken.

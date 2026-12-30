# Zoom viewfinder, 0.45 to 0.79 times

- lens: US5448411A/example-2-panorama
- source: US5448411A
- example: EXAMPLE 2, setting panorama in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus with a switch for panorama pictures. In the panorama setting the two
eyepiece lenses move and make the cropped picture larger. This is the panorama setting; it shows the
scene 0.45 to 0.79 times as large as the bare eye sees it.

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
- Half field: 27.8 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d10 | d12 |
|---|---|---|---|---|---|
| 1 | 27.8 | 9.79 | 0.684 | 1.985 | 3.02 |
| 2 | 21 | 7.251 | 3.673 | 1.985 | 3.02 |
| 3 | 15.8 | 5.308 | 7.638 | 1.985 | 3.02 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.3606 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 4.2834 | d2 | air | asphere |
| 3 | 8.6765 | 4 | 1.49241 / 57.66 | element 2 |
| 4 | -9.6727 | d4 | air | asphere |
| 5 | -6.5688 | 1.515 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -6.0224 | 0.5 | air |  |
| 7 | infinity | 22.211 | 1.49241 / 57.66 | element 4 |
| 8 | -10.2142 | 1 | air |  |
| 9 | infinity | 10 | 1.49241 / 57.66 | plate or prism, drawn straight |
| 10 | infinity | d10 | air |  |
| 11 | -11.7641 | 1 | 1.58423 / 30.49 | element 5 |
| 12 | -570.234 | d12 | air |  |
| 13 | 8.6806 | 5.5 | 1.49241 / 57.66 | element 6, asphere |
| 14 | -14.0564 | 20.266 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.6618E-03 | 3.0507E-04 | -4.7167E-05 | 1.9877E-06 |
| 4 | 0 | 3.8614E-04 | -9.7699E-06 | 5.9157E-07 | -1.8729E-08 |
| 5 | 0 | -9.767E-04 | 8.929E-05 | -2.4937E-05 | 1.8774E-06 |
| 13 | 0 | -6.5548E-04 | 4.4394E-06 | -9.934E-08 | -5.2309E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.45 |  | 0.006 | printed | EXAMPLE 2, setting panorama in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.6 |  | 0.006 | printed | EXAMPLE 2, setting panorama in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.79 |  | 0.0079 | printed | EXAMPLE 2, setting panorama in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.456, 0.600, 0.791 in the positions 1 to 3;
  the light reaches the eye with -0.43 to -0.29 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- This is the setting (b), panorama: the two lenses of the eyepiece have moved apart and enlarge the
  picture.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The patent prints r6 = 6.0224. With r6 = -6.0224 all six printed magnifications follow (within 1
  to 2 percent) and the light leaves nearly parallel; with the plus sign there is no usable finder.
  The minus sign was lost.
- The table was read by an AI from the text of the patent and traced before it was taken.

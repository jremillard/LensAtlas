# Infrared zoom telescope, 1 to 8 times, five lenses

- lens: US4802717A/embodiment-1
- source: US4802717A
- example: Embodiment 1, tables I and II in text.md
- type: infrared telescope
- elements: 5
- surfaces: sphere, conic
- materials: model glass
- configurations: 4
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A zoom telescope for heat cameras in aircraft, by Hughes. It stands in front of a camera with a
fiInfrared afocal zoom telescopeed lens. Four lenses are germanium and one is zinc selenide. At a
magnification of 1 the pilot sees the scene in its real size. From the patent "Infrared afocal zoom
telescope".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Aperture: see the table.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | entrance pupil diameter | d2 | d4 | d8 | d11 |
|---|---|---|---|---|---|---|
| 1 | 8 | 203.2 | 158.1183 | 2.49784 | 12.76797 | 44.29506 |
| 2 | 4.3 | 109.22 | 114.34572 | 46.27042 | 30.27959 | 26.7843 |
| 3 | 2 | 50.8 | 70.57339 | 90.04275 | 14.40269 | 42.6593 |
| 4 | 1 | 25.4 | 26.80081 | 133.81533 | 2.54 | 54.52364 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 252.08484 | 25.4 | 4.003 |  |
| 2 | 343.46388 | d2 | air | asphere |
| 3 | 9141.8664 | 6.35 | 4.003 |  |
| 4 | 165.09746 | d4 | air |  |
| 5 | 165.09746 | 12.6746 | 4.003 |  |
| 6 | 1039.78456 | 6.223 | air |  |
| 7 | -312.34634 | 6.35 | 2.407 |  |
| 8 | -476.86976 | d8 | air |  |
| 9 | infinity | 44.85386 | air | stop |
| 10 | -135.7503 | 3.048 | 4.003 |  |
| 11 | -4091.559 | d11 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.085256 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles | 8 |  | 0.48 | printed | table II |
| gamma_2 | angular magnification, absolute value | position 2, small angles | 4.3 |  | 0.258 | printed | table II |
| gamma_3 | angular magnification, absolute value | position 3, small angles | 2 |  | 0.12 | printed | table II |
| gamma_4 | angular magnification, absolute value | position 4, small angles | 1 |  | 0.06 | printed | table II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches and multiplied by 25.4.
- The indices are 4.003 for germanium and 2.407 for zinc selenide, printed without a wavelength. The
  telescope is for 8 to 12 micrometers, so 10 is used.
- The exit pupil is about 1 inch wide. The entrance pupil diameters are this number times the
  magnification.
- The printed spaces are called typical and the magnifications are rounded.
- The table was read by an AI from the text of the patent and traced before it was taken.

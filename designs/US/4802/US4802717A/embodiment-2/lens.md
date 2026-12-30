# Infrared zoom telescope, 0.5 to 6 times, five lenses

- lens: US4802717A/embodiment-2
- source: US4802717A
- example: Embodiment 2, tables III and IV in text.md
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
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | entrance pupil diameter | d2 | d4 | d8 | d10 | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 134.11 | 108.73232 | 2.70256 | 29.06522 | 34.58972 | 1.11 |
| 2 | 4 | 89.41 | 95.48368 | 15.9512 | 31.02356 | 32.62884 | 1.7 |
| 3 | 1 | 22.35 | 50.63744 | 60.79744 | 10.32764 | 53.3273 | 6.8 |
| 4 | 0.5 | 11.18 | 18.53438 | 92.9005 | 2.70256 | 60.95238 | 13.65 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.05218 | 20.7391 | 4.003 |  |
| 2 | 291.97554 | d2 | air | asphere |
| 3 | -737.60076 | 5.0673 | 4.003 |  |
| 4 | 110.46206 | d4 | air |  |
| 5 | 110.46206 | 11.32586 | 4.003 |  |
| 6 | 3364.1538 | 4.78536 | air |  |
| 7 | -188.24956 | 8.4455 | 2.407 |  |
| 8 | -263.61644 | d8 | air |  |
| 9 | -249.71756 | 7.81304 | 4.003 |  |
| 10 | 296.23766 | d10 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.13882 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles | 6 |  | 0.27 | printed | table IV |
| gamma_2 | angular magnification, absolute value | position 2, small angles | 4 |  | 0.18 | printed | table IV |
| gamma_3 | angular magnification, absolute value | position 3, small angles | 1 |  | 0.045 | printed | table IV |
| gamma_4 | angular magnification, absolute value | position 4, small angles | 0.5 |  | 0.0225 | printed | table IV |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches and multiplied by 25.4.
- The indices are 4.003 for germanium and 2.407 for zinc selenide, printed without a wavelength. The
  telescope is for 8 to 12 micrometers, so 10 is used.
- The exit pupil is 0.88 inch wide. The entrance pupil diameters are this number times the
  magnification.
- The printed spaces are called typical and the magnifications are rounded.
- Field: the longer side of the picture. Printed are 2.22 degrees at 6 times and 27.3 degrees at 0.5
  times, both full angles. The other two are the printed exit field of 13.6 degrees divided by the
  magnification. The stop is said to stand beside the last lens.
- Stop: the text says that the stop S1 is mounted next to the rear zoom lens and moves with it,
  without a distance. The front of that lens is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.

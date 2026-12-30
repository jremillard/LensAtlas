# Projection system with a curved mirror, 13 lenses

- lens: US9195037B2/example-1
- source: US9195037B2
- example: Example 1, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Fujifilm, from the patent "Projection
display apparatus". 13 lenses make a real image of the display. A curved aspheric mirror behind them
enlarges it on the screen. All surfaces share one axis, and the display lies beside it. The table
runs from the display to the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.1565 from surface 1.
- Stop: surface 15, diameter 26.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 4.97 | 1.5168 / 64.2 | plane plate |
| 2 | sphere | infinity | 9.1 | air |  |
| 3 | sphere | infinity | 31.5 | 1.5168 / 64.2 | plane plate |
| 4 | sphere | infinity | 5.78 | air |  |
| 5 | sphere | 45.977 | 5.66 | 1.834 / 37.2 |  |
| 6 | sphere | 863.159 | 0.2 | air |  |
| 7 | sphere | 32.554 | 1.65 | 1.8061 / 33.3 |  |
| 8 | sphere | 18.142 | 12.12 | 1.497 / 81.5 |  |
| 9 | sphere | 479.463 | 0.2 | air |  |
| 10 | even asphere | 109.887 | 4.13 | 1.51007 / 56.2 |  |
| 11 | even asphere | -688.75 | 0.96 | air |  |
| 12 | sphere | 287.491 | 2.25 | 1.72825 / 28.3 |  |
| 13 | sphere | 20.022 | 6.5 | 1.497 / 81.5 |  |
| 14 | sphere | 164.202 | 16.84 | air |  |
| 15 | sphere | infinity | 9.5 | air | stop |
| 16 | sphere | 122.643 | 6.53 | 1.6131 / 44.4 |  |
| 17 | sphere | -40.97 | 19.86 | air |  |
| 18 | sphere | 37.877 | 8.97 | 1.72047 / 34.7 |  |
| 19 | sphere | -74.671 | 2.25 | 1.59522 / 67.7 |  |
| 20 | sphere | 24.968 | 10.81 | air |  |
| 21 | sphere | -18.032 | 2.7 | 1.7552 / 27.5 |  |
| 22 | sphere | -195.991 | 3.3 | 1.713 / 53.9 |  |
| 23 | sphere | -60.576 | 0.47 | air |  |
| 24 | even asphere | -29.751 | 6 | 1.491 / 57.6 |  |
| 25 | even asphere | -26.591 | 26.92 | air |  |
| 26 | even asphere | -166.313 | 6 | 1.491 / 57.6 |  |
| 27 | even asphere | 50.889 | 62.4 | air |  |
| 28 | even asphere | 170.155 | -535 | mirror |  |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 0 | 0 | -7.0965175E-06 | 6.6740321E-07 | 5.9366375E-09 | 2.2056261E-10 | -2.2976042E-10 | 2.8130175E-11 | -1.0008012E-12 | 0 | 0 |
| 11 | 1741.5632 | 0 | -3.0437364E-06 | 2.4238951E-06 | -1.8425494E-07 | 2.7533282E-09 | 7.5083851E-10 | -4.0852765E-11 | 2.5677192E-13 | 0 | 0 |
| 24 | 0 | 0 | 6.4434016E-05 | 1.515571E-06 | -1.7771839E-07 | -2.7284014E-09 | 2.9481324E-10 | -5.0110733E-12 | 1.4118444E-13 | 6.7898358E-15 | -3.8632283E-16 |
| 25 | 0 | 0 | 4.2469454E-05 | 2.2460034E-06 | -6.5026127E-08 | -4.2997846E-09 | -4.8799995E-11 | 6.0170694E-12 | 1.9909529E-13 | -4.445599E-15 | -8.1234084E-17 |
| 26 | 28.764165 | -1.4285193E-04 | -1.4156919E-04 | 7.3161249E-06 | -1.1931839E-07 | 1.3761798E-09 | -6.5747054E-11 | -5.0883144E-12 | 2.4805008E-14 | 1.3064337E-14 | -2.4647294E-16 |
| 27 | -0.074411 | -1.2678382E-04 | -1.641784E-04 | 1.0435962E-05 | -2.0754614E-07 | -3.9427844E-09 | 1.4814652E-10 | 3.1853809E-12 | -1.2458466E-13 | -1.0510833E-15 | 4.7664033E-17 |
| 28 | 0 | 0 | -3.205545E-08 | -3.4954735E-09 | 1.6727633E-11 | 4.1806214E-13 | -5.4469572E-15 | 2.6300426E-17 | -7.684818E-20 | 2.8198644E-22 | -7.667083E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dd | length of the lens group: sum of the thicknesses from the first curved surface to the last lens surface |  | 153.8 | mm | 0.02 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
  Only so is the picture sharp.
- The diameter of the stop is given in the text.
- The patent does not print where the display lies. Its distance was calculated from the paraxial
  image on the screen.
- Traced with real rays, points of the display up to 11 mm from the axis are sharp on the screen,
  and the picture has almost no distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.

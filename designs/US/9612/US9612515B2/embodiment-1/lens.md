# Projection system with a curved mirror, 14 lenses

- lens: US9612515B2/embodiment-1
- source: US9612515B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a wall very close to the projector, by Young Optics, from the patent
"Projection apparatus and projection lens thereof capable of reducing focal length and aberration".
14 lenses make a real image of the display. A concave aspheric mirror behind them enlarges it on the
screen, 135 to 151 times. 5 surfaces are aspheric. All surfaces share one axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 28.75 from surface 1.
- Stop: surface 13.
- F-number: not given in the lens table. No expected value depends on it. Use F/2 for drawings.
- Fields, object height in mm as (x, y): (0, 3.7), (0, 7.4), (0, 11).
- Image: the screen, at the last thickness behind the mirror.

| position | d26 |
|---|---|
| 1 | -338 |
| 2 | -381 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 96.09211 | 7.24 | 1.84666 / 23.7779 |  |
| 2 | sphere | -57.08738 | 0.8820518 | air |  |
| 3 | sphere | 48.64836 | 9.7 | 1.603112 / 60.6411 |  |
| 4 | sphere | -37.55945 | 2.26 | 1.834044 / 37.2956 |  |
| 5 | sphere | 26.21725 | 6.13 | 1.48749 / 70.2363 |  |
| 6 | sphere | 451.5574 | 0.2 | air |  |
| 7 | sphere | 33.93677 | 4.34 | 1.497 / 81.6103 |  |
| 8 | sphere | 342.2145 | 0.2 | air |  |
| 9 | sphere | 28.64001 | 2.2 | 1.850249 / 32.1701 |  |
| 10 | sphere | 15.26828 | 10.6 | 1.48749 / 70.2363 |  |
| 11 | sphere | -25.86209 | 2.2 | 1.834044 / 37.2956 |  |
| 12 | sphere | 66.17618 | 4.510246 | air |  |
| 13 | sphere | infinity | 2.810709 | air | stop |
| 14 | sphere | 38.46835 | 5.72 | 1.517417 / 52.4309 |  |
| 15 | sphere | -30.6446 | 16.10209 | air |  |
| 16 | sphere | -19.61485 | 2.2 | 1.497 / 81.6103 |  |
| 17 | sphere | -30.81011 | 15.18138 | air |  |
| 18 | sphere | 453.1946 | 10.01 | 1.6668 / 33.055 |  |
| 19 | sphere | -33.70976 | 2.943991 | air |  |
| 20 | sphere | -26.01573 | 3.42 | 1.497 / 81.6103 |  |
| 21 | sphere | 200.6503 | 34.50412 | air |  |
| 22 | even asphere | -11.43961 | 5.86 | 1.525279 / 55.9508 |  |
| 23 | even asphere | -10.20188 | 25.45617 | air |  |
| 24 | even asphere | -10.91849 | 5.74 | 1.525279 / 55.9508 |  |
| 25 | even asphere | -66.6947 | 32.2 | air |  |
| 26 | even asphere | 41.19219 | d26 | mirror |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 22 | -0.9557899 | 3.700938E-06 | 1.457857E-08 | -5.576079E-13 | -3.237477E-14 | 1.494139E-16 | -1.277339E-19 |
| 23 | -1.000003 | 1.510933E-05 | 6.527421E-09 | 1.745078E-11 | -5.865047E-15 | -1.329628E-17 | 4.732803E-21 |
| 24 | -3.024055 | -1.069443E-05 | 5.757707E-09 | -8.437313E-12 | 7.923606E-15 | -2.572874E-18 | 2.08025E-22 |
| 25 | -1.390225 | -6.779562E-06 | 3.805037E-09 | -2.888608E-12 | 1.304094E-15 | -2.528059E-19 | 8.491363E-24 |
| 26 | -4.10541 | -8.257339E-08 | 7.08679E-12 | -3.624534E-16 | 9.932639E-21 | -1.103588E-25 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_ratio | magnification at position 2 divided by magnification at position 1 |  | 1.115 |  | 0.015 | printed | text: screen of 87 inches at 338 mm and 97 inches at 381 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the F-number of the embodiment as 2.
- The table prints no distance between the display and surface 1 and names no plates there. The
  distance in air at which the picture is sharpest on a flat screen, found by ray tracing, is 28.75
  mm. With it the picture is sharp up to 11 mm from the axis (about 3 mm on a screen 135 times as
  large).
- The table gives the distance behind the mirror as 0. The text gives a projection distance of 338
  to 381 mm for screens of 87 to 97 inches. The diagonal of the display is then 16.4 mm.
- The patent gives no F-number. The fields end at 11 mm; the text gives only the ratio of the
  smallest to the largest distance of the display from the axis, 0.1 to 0.5.
- The aspheric table counts surfaces without the stop. Here the stop is surface 13, so S13 to S25 of
  the patent are surfaces 14 to 26.
- Between the lenses and the mirror lies a real image of the display with strong errors, which the
  mirror corrects.
- The table was read by an AI from the text of the patent and traced before it was taken.

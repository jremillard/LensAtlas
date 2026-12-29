# Lithography lens 1:10, i-line 365 nm

- lens: US4883345A/table-1
- source: US4883345A
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.365
- reading: AI

## Description

A lens for a chip-making machine that prints the pattern of a reticle ten times smaller on a silicon
wafer, by Nikon. It works with the i-line of a mercury lamp. In the patent the air between some of
the lenses has its own pressure, so that the weather does not change the size of the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the i-line (365.0 nm). The patent has no Abbe numbers.

## System

- Object at a distance of 259.78958 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.869 | 9.9757 | 1.50415 |  |
| 2 | -81.463 | 3.4292 | 1.6025 |  |
| 3 | 51.497 | 14.0284 | air |  |
| 4 | 540.127 | 4.9879 | 1.6025 |  |
| 5 | 62.562 | 41.7734 | air |  |
| 6 | -68.026 | 9.664 | 1.56226 |  |
| 7 | -74.295 | 4.0526 | air |  |
| 8 | 1355.174 | 15.5871 | 1.50415 |  |
| 9 | -73.556 | 10.2875 | air |  |
| 10 | 135.968 | 10.5992 | 1.53639 |  |
| 11 | -200.047 | 13.0932 | air |  |
| 12 | 81.78 | 9.3523 | 1.56226 |  |
| 13 | 160.244 | 24.0041 | air |  |
| 14 | -463.012 | 9.664 | 1.53639 |  |
| 15 | -146.454 | 2.8057 | 1.6025 |  |
| 16 | 64.241 | 34.9151 | air |  |
| 17 | 49.495 | 8.417 | 1.62753 |  |
| 18 | 30.04 | 11.2227 | air |  |
| 19 | -16.997 | 2.4939 | 1.6025 |  |
| 20 | 351.559 | 11.5345 | 1.50415 |  |
| 21 | -22.572 | 1.247 | air |  |
| 22 | -654.159 | 9.9757 | 1.50415 |  |
| 23 | -74.328 | 4.7515 | air |  |
| 24 | 153.245 | 11.5345 | 1.53639 |  |
| 25 | -275.846 | 8.7288 | air |  |
| 26 | 50.468 | 7.1701 | 1.56226 |  |
| 27 | 144.706 | 10.911 | air |  |
| 28 | 41.105 | 7.274 | 1.56226 |  |
| 29 | -387.53 | 11.2227 | air |  |
| 30 | -95.337 | 3.1174 | 1.62753 |  |
| 31 | -291.362 | 12.4697 | air |  |

Materials are the refractive index at 365.0 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 12.4697 | mm | 0.0499 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the numerical aperture or the magnification. The magnification that
  follows is -0.1000. Up to a numerical aperture of 0.35 the path difference on the axis stays below
  0.2 waves.
- The table was read by an AI from the text of the patent and traced before it was taken.

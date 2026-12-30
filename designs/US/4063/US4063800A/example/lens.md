# Zoom lens for a film projector, F/1.0

- lens: US4063800A/example
- source: US4063800A
- example: Example, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A very bright zoom lens for a film projector with three groups. The first two move, the third stands
still. By Nippon Kogaku (Nikon).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | d3 | d6 | d20 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 0.1064 | 1.5233 | 0.6406 | 1 | 12.2 |
| 2 | 0.8111 | 0.8186 | 0.6471 |  |  |
| 3 | 1.4299 | 0.1999 | 0.6354 | 1 | 6.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4 | 0.55 | 1.56384 / 60.8 |  |
| 2 | -4 | 0.1063 | 1.79504 / 28.4 |  |
| 3 | -9.3444 | d3 | air |  |
| 4 | -5.2244 | 0.0688 | 1.70154 / 41.1 |  |
| 5 | 0.997 | 0.275 | 1.80518 / 25.5 |  |
| 6 | 2.0774 | d6 | air |  |
| 7 | 7.3731 | 0.2063 | 1.65160 / 58.5 |  |
| 8 | -7.3731 | 0.0063 | air |  |
| 9 | 1.5972 | 0.1688 | 1.76684 / 46.6 |  |
| 10 | 5.76 | 0.0125 | air |  |
| 11 | 0.7907 | 0.325 | 1.74443 / 49.4 |  |
| 12 | -10 | 0.0625 | 1.62004 / 36.3 |  |
| 13 | 0.4406 | 0.4938 | air |  |
| 14 | -0.5081 | 0.1438 | 1.74077 / 27.7 |  |
| 15 | 0.8931 | 0.45 | 1.71300 / 53.9 |  |
| 16 | -0.8931 | 0.0125 | air |  |
| 17 | 2.3246 | 0.2813 | 1.71300 / 53.9 |  |
| 18 | -2.3246 | 0.0063 | air |  |
| 19 | 1.2196 | 0.1875 | 1.71300 / 53.9 |  |
| 20 | 14.0026 | d20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 1.33 | mm | 0.004 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 1.75 | mm | 0.004 | printed | table of the variable spaces |
| bf_1 | distance from the last surface to the image | position 1 | 0.6406 | mm | 0.001 | printed | table of the variable spaces (Back-focus) |
| bf_2 | distance from the last surface to the image | position 2 | 0.6471 | mm | 0.001 | printed | table of the variable spaces (Back-focus) |
| bf_3 | distance from the last surface to the image | position 3 | 0.6354 | mm | 0.001 | printed | table of the variable spaces (Back-focus) |
| f1 | focal length of surfaces 1 to 3 |  | 6.0076 | mm | 0.01 | printed | f_1 |
| f2 | focal length of surfaces 4 to 6 |  | -2.3741 | mm | 0.005 | printed | f_2 (printed without its minus sign) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a shortest focal length of 1. The unit is called mm here.
- The claims print r14 = 0.5081. The table prints -0.5081, and with it all printed focal lengths and
  distances come out.
- The printed full fields are 24.4 and 13.8 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Projection zoom lens, 14 elements, 13 to 19.6 mm, f/2.55 to 3.34

- lens: US9664883B2/comparative-example
- source: US9664883B2
- example: Comparative Example, in text.md
- type: projection zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 13 to 19.6
- f_number: 2.55 to 3.34
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Image display device". It has 14 elements with 4
aspheric surfaces. The focal length is 13 to 19.6 mm at f/2.55 to 3.34, with a half field of 42.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 20.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d6 | d13 | d15 | d20 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13 | 2.55 | 42.1 | 1600 | 7.36 | 12.45 | 16.12 | 1.95 | 31.779 |
| 2 | not given | not given | not given | 1600 | 18.19 | 4.11 | 9.19 | 6.39 | 33.068 |
| 3 | 19.6 | 3.34 | not given | 1600 | 25.2 | 0.92 | 0.8 | 10.96 | 32.814 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.418 | 2.3 | 1.834 / 37.3 |  |
| 2 | 26.303 | 3.95 | air |  |
| 3 | -125.028 | 4 | 1.53159 / 55.7 | asphere |
| 4 | 732.97 | 3 | air | asphere |
| 5 | 32.238 | 2 | 1.84666 / 23.8 |  |
| 6 | 26.356 | d6 | air |  |
| 7 | -118.84 | 3.87 | 1.74077 / 27.8 |  |
| 8 | -45.762 | 0.3 | air |  |
| 9 | 184.166 | 1.5 | 1.497 / 81.5 |  |
| 10 | 15.966 | 6.22 | air |  |
| 11 | -502.581 | 4.97 | 1.64769 / 33.8 |  |
| 12 | -23.374 | 1.8 | 1.7725 / 49.6 |  |
| 13 | 104.119 | d13 | air |  |
| 14 | 92.233 | 4.37 | 1.72 / 46.0 |  |
| 15 | -54.778 | d15 | air |  |
| 16 | 35.578 | 3 | 1.6935 / 53.2 |  |
| 17 | 97.371 | 1.86 | air |  |
| 18 | 28.242 | 5.18 | 1.497 / 81.5 |  |
| 19 | -44.018 | 0.3 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | -96.119 | 1.5 | 1.834 / 37.3 |  |
| 22 | 13.419 | 4.35 | 1.48749 / 70.4 |  |
| 23 | -59.541 | 2.52 | air |  |
| 24 | -14.189 | 1.93 | 1.8061 / 40.9 |  |
| 25 | -26.646 | 0.3 | air |  |
| 26 | 71.938 | 5.33 | 1.48749 / 70.4 | asphere |
| 27 | -16.428 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.1 | plane plate |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.8668E-05 | -1.5618E-07 | 2.4809E-10 | 2.7642E-15 | -4.8267E-16 | 4.5637E-19 | -1.5639E-22 |
| 4 | 0 | 8.1152E-05 | -7.1789E-08 | -1.2676E-10 | 6.7859E-13 | 7.8175E-16 | -5.5994E-18 | 4.4762E-21 |
| 26 | 0 | -1.0294E-05 | 2.3078E-08 | 2.5604E-10 | 6.4445E-12 | 0 | 0 | 0 |
| 27 | 0 | 1.7947E-05 | 1.4301E-07 | -7.5248E-10 | 1.1398E-11 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.078 | printed | lens table in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.1176 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes backwards here, from the screen to the mirror chip, as in the table.
- The patent does not print Bf, the space in front of the cover glass of the chip. It is calculated
  for the screen at the printed distance of 1600 mm, so that the picture falls on the back of the
  cover glass; it includes the small gap between the glass and the chip, which is not printed. The
  first lens group stands still.
- This is the comparative example, whose last lens group stands still. The patent says that its
  picture is much less sharp than that of the others, and so it is here. Since the last group stands
  still, Bf should be the same at all three positions; the calculated focus moves by 1.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

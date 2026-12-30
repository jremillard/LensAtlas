# Projection zoom lens, 13 elements, 13 to 19.6 mm, f/2.55 to 3.35

- lens: US9664883B2/example-5
- source: US9664883B2
- example: Example 5, in text.md
- type: projection zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 13 to 19.6
- f_number: 2.55 to 3.35
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Image display device". It has 13 elements with 4
aspheric surfaces. The focal length is 13 to 19.6 mm at f/2.55 to 3.35, with a half field of 42.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d6 | d13 | d15 | d18 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13 | 2.55 | 42.1 | 1600 | 6.9 | 18.58 | 11.32 | 1.41 | 32.333 |
| 2 | not given | not given | not given | 1600 | 11.19 | 7.98 | 11.09 | 2.08 | 38.347 |
| 3 | 19.6 | 3.35 | not given | 1600 | 11.78 | 1.58 | 9.95 | 2.89 | 44.652 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.747 | 2.3 | 1.834 / 37.3 |  |
| 2 | 26.475 | 6.33 | air |  |
| 3 | -56.542 | 4 | 1.53159 / 55.7 | asphere |
| 4 | -123.318 | 3.09 | air | asphere |
| 5 | 55.529 | 2 | 1.84666 / 23.8 |  |
| 6 | 26.86 | d6 | air |  |
| 7 | 86.821 | 5.85 | 1.74077 / 27.8 |  |
| 8 | -51.249 | 0.3 | air |  |
| 9 | -118.15 | 1.5 | 1.497 / 81.5 |  |
| 10 | 19.644 | 7.33 | air |  |
| 11 | -31.042 | 6 | 1.64769 / 33.8 |  |
| 12 | -18.981 | 1.8 | 1.7725 / 49.6 |  |
| 13 | -43.602 | d13 | air |  |
| 14 | 34.287 | 4.26 | 1.72 / 43.6 |  |
| 15 | -1505.39 | d15 | air |  |
| 16 | 17.516 | 6 | 1.497 / 81.5 |  |
| 17 | -177.061 | 0.3 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | -123.699 | 1.5 | 1.834 / 37.3 |  |
| 20 | 11.537 | 4.6 | 1.48749 / 70.4 |  |
| 21 | -66.81 | 2.35 | air |  |
| 22 | -15.505 | 1.6 | 1.8061 / 40.9 |  |
| 23 | -29.591 | 0.3 | air |  |
| 24 | 48.37 | 4.91 | 1.48749 / 70.4 | asphere |
| 25 | -16.871 | d25 | air | asphere |
| 26 | infinity | 1 | 1.5168 / 64.1 | plane plate |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.7909E-05 | -1.5781E-07 | 2.5209E-10 | -5.053E-14 | -4.6002E-16 | 8.8615E-19 | -6.7085E-22 |
| 4 | 0 | 7.4653E-05 | -8.4976E-08 | -1.1802E-10 | 7.218E-13 | 8.1085E-16 | -6.0194E-18 | 5.6661E-21 |
| 24 | 0 | -1.2037E-05 | -3.5165E-09 | 7.4397E-10 | -9.7127E-13 | 0 | 0 | 0 |
| 25 | 0 | 2.4235E-05 | 5.884E-08 | -4.3687E-10 | 6.1522E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.117 | printed | lens table in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.1764 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes backwards here, from the screen to the mirror chip, as in the table.
- The patent does not print Bf, the space in front of the cover glass of the chip. It is calculated
  for the screen at the printed distance of 1600 mm, so that the picture falls on the back of the
  cover glass; it includes the small gap between the glass and the chip, which is not printed. The
  first lens group stands still.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Projection lens, 5 elements, 8.888 mm

- lens: US8228611B2/example-2
- source: US8228611B2
- example: second embodiment, tables 3 and 4, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.888
- f_number: not given
- half_field_deg: 23.75
- wavelength_um: 0.5876
- reading: AI

## Description

A small projection lens with little distortion by Young Optics Inc. from the patent "Lens module",
for a pocket projector. It has 5 elements. Light is traced from the screen to the light valve. The
focal length is 8.888 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 750 from surface 1.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 23.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.296193 | 0.7 | 1.53116 / 56.04383 | element 1, asphere |
| 2 | 5.649228 | 2.588363 | air | asphere |
| 3 | -4.46544 | 3.489375 | 1.53116 / 56.04383 | element 2, asphere |
| 4 | -3.8525 | 0.1 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 5.951511 | 2.258944 | 1.772454 / 50.74945 | element 3 |
| 7 | -28.4526 | 0.1 | air |  |
| 8 | 28.37077 | 0.989484 | 1.631919 / 23.41612 | element 4, asphere |
| 9 | 3.223802 | 6.997602 | air | asphere |
| 10 | 7.756468 | 2.910413 | 1.53116 / 56.04383 | element 5, asphere |
| 11 | -240.875 | 0.430301 | air |  |
| 12 | infinity | 0.4 | 1.508469 / 61.1878 | cover glass |
| 13 | infinity | 0.306 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -2.9189E-03 | 2.3684E-04 | -2.7969E-06 | -2.4992E-07 | 5.6704E-09 |
| 2 | 0 | 0 | -3.7671E-03 | 3.146E-04 | 4.6075E-06 | -1.1296E-06 | 7.9349E-08 |
| 3 | 0 | 0 | -1.0876E-03 | 1.2826E-04 | -1.2169E-06 | 2.9461E-07 | -2.0421E-08 |
| 4 | 0 | 0 | 3.1777E-03 | -5.5366E-05 | 1.8156E-05 | -1.4191E-06 | 8.4107E-08 |
| 8 | 0 | 0 | 8.5359E-04 | -2.8994E-04 | 3.7125E-05 | -3.5106E-06 | 1.3944E-07 |
| 9 | 0 | 0 | -4.8296E-03 | 3.5864E-06 | 6.5949E-06 | -3.715E-06 | 4.469E-08 |
| 10 | 0 | 0 | -1.7855E-04 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.888 | mm | 0.0356 | printed | lens table of second embodiment, tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. 750 mm is calculated from the printed place of the
  light valve.
- The table was read by an AI from the text of the patent and traced before it was taken.

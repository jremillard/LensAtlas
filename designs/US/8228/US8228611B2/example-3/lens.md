# Projection lens, 5 elements, 10.695 mm

- lens: US8228611B2/example-3
- source: US8228611B2
- example: third embodiment, tables 5 and 6, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.695
- f_number: not given
- half_field_deg: 20.265
- wavelength_um: 0.5876
- reading: AI

## Description

A small projection lens with little distortion by Young Optics Inc. from the patent "Lens module",
for a pocket projector. It has 5 elements. Light is traced from the screen to the light valve. The
focal length is 10.695 mm.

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
- Half field: 20.265 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.47584 | 0.7 | 1.53116 / 56.04383 | element 1, asphere |
| 2 | 11.48618 | 0.21994 | air | asphere |
| 3 | 172.902 | 1.763714 | 1.53116 / 56.04383 | element 2, asphere |
| 4 | -4.02188 | 0.1 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 4.909292 | 2.324839 | 1.772739 / 48.86895 | element 3 |
| 7 | 171.7792 | 0.1 | air |  |
| 8 | 12.27271 | 0.7 | 1.631919 / 23.41612 | element 4, asphere |
| 9 | 3.090737 | 8.207207 | air | asphere |
| 10 | 7.527813 | 2.814779 | 1.53116 / 56.04383 | element 5 |
| 11 | -83.3237 | 0.69248 | air |  |
| 12 | infinity | 0.4 | 1.508469 / 61.1878 | cover glass |
| 13 | infinity | 0.306 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -6.9618E-04 | 2.4326E-04 | 5.7052E-06 | 4.9465E-07 | -5.9924E-08 |
| 2 | 0 | 0 | -5.1393E-03 | 6.2863E-05 | 1.4176E-05 | 4.3113E-07 | -1.6988E-08 |
| 3 | 0 | 0 | -1.1108E-03 | 1.3185E-04 | -1.1728E-06 | 3.966E-07 | -5.4129E-08 |
| 4 | 0 | 0 | 4.5497E-03 | 1.0414E-04 | 2.4897E-05 | -2.7072E-06 | 5.7832E-08 |
| 8 | 0 | 0 | 2.6914E-03 | -6.9995E-04 | 2.4785E-05 | 3.086E-07 | -1.1648E-08 |
| 9 | 0 | 0 | -3.2639E-03 | -2.2009E-04 | -7.3391E-05 | 1.116E-05 | -8.3395E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.695 | mm | 0.0428 | printed | lens table of third embodiment, tables 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. 750 mm is calculated from the printed place of the
  light valve.
- The table was read by an AI from the text of the patent and traced before it was taken.

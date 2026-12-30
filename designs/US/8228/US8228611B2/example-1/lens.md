# Projection lens, 5 elements, 9.929 mm

- lens: US8228611B2/example-1
- source: US8228611B2
- example: first embodiment, tables 1 and 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.929
- f_number: not given
- half_field_deg: 20.425
- wavelength_um: 0.5876
- reading: AI

## Description

A small projection lens with little distortion by Young Optics Inc. from the patent "Lens module",
for a pocket projector. It has 5 elements. Light is traced from the screen to the light valve. The
focal length is 9.929 mm.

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
- Half field: 20.425 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.13926 | 0.8 | 1.666816 / 31.37883 | element 1 |
| 2 | -10.5939 | 0.548844 | air |  |
| 3 | -4.75711 | 3.19823 | 1.67679 / 57.83832 | element 2, asphere |
| 4 | -4.23989 | 1 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 5.393974 | 2.502047 | 1.617965 / 62.60566 | element 3 |
| 7 | -18.559 | 0.1 | air |  |
| 8 | 16.98693 | 0.8 | 1.68916 / 30.48596 | element 4, asphere |
| 9 | 3.146381 | 7.379251 | air | asphere |
| 10 | 7.498392 | 3.045746 | 1.514562 / 72.30905 | element 5 |
| 11 | 95.87982 | 0.390549 | air |  |
| 12 | infinity | 0.4 | 1.508469 / 61.1878 | cover glass |
| 13 | infinity | 0.306 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 1.0078E-03 | 7.9502E-05 | -1.5496E-05 | 1.6867E-06 | -5.4521E-08 |
| 4 | 0 | 0 | 2.6085E-03 | -3.7372E-05 | 9.541E-06 | -6.1046E-07 | 3.1154E-08 |
| 8 | 0 | 0 | -8.1796E-04 | -4.4981E-04 | 9.3352E-05 | -1.018E-05 | 4.4544E-07 |
| 9 | 0 | 0 | -5.9068E-03 | -5.2819E-04 | 1.266E-04 | -1.8805E-05 | 7.6003E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.929 | mm | 0.0397 | printed | lens table of first embodiment, tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. 750 mm is calculated from the printed place of the
  light valve.
- The table was read by an AI from the text of the patent and traced before it was taken.

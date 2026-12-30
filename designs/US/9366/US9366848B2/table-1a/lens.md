# Wafer lens of six parts, 2.062 mm f/2.4, 72 degrees, example 1

- lens: US9366848B2/table-1a
- source: US9366848B2
- example: Tables 1A and 1B, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.062
- f_number: 2.4
- half_field_deg: 36
- wavelength_um: 0.5893
- reading: AI

## Description

A camera lens by OmniVision from the patent "Wafer-level lens systems and methods for manufacturing
the same". Six small lenses of plastic sit on both sides of three glass plates, made many at once on
a whole wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the D line (589.3 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Aperture: not given in the text. The F-number is 2.4.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.015 | 0.244 | 1.511 / 57 | lens 1, face 1, asphere |
| 2 | infinity | 0 | air | lens 1, face 2 |
| 3 | infinity | 0 | air | aperture stop |
| 4 | infinity | 0.3 | 1.517 / 63 | glass plate 220(1) |
| 5 | infinity | 0.02 | 1.595 / 30 | lens 2, face 1 |
| 6 | 5.521 | 0.308 | air | lens 2, face 2, asphere |
| 7 | -1.88 | 0.02 | 1.595 / 30 | lens 3, face 1, asphere |
| 8 | infinity | 0 | air | lens 3, face 2 |
| 9 | infinity | 0.3 | 1.517 / 63 | glass plate 220(2) |
| 10 | infinity | 0.345 | 1.520 / 50 | lens 4, face 1 |
| 11 | -0.715 | 0.038 | air | lens 4, face 2, asphere |
| 12 | 1.679 | 0.046 | 1.520 / 50 | lens 5, face 1, asphere |
| 13 | infinity | 0 | air | lens 5, face 2 |
| 14 | infinity | 0.3 | 1.517 / 63 | glass plate 220(3) |
| 15 | infinity | 0.026 | 1.520 / 50 | lens 6, face 1 |
| 16 | 0.597 | 0.476 | air | lens 6, face 2, asphere |
| 17 | infinity | 0.4 | 1.517 / 63 | cover glass 240 |
| 18 | infinity | 0.04 | air | Gap |

Materials are index / Abbe number: 1.517 is glass, the others are plastics.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.0401 | 1.107E-01 | 1.2978E+00 | -1.2442E+01 | 5.69838E+01 | -9.24287E+01 | 0 |
| 6 | -9.7415 | 1.749E-01 | -9.057E-01 | 1.32694E+01 | -5.61152E+01 | 8.25919E+01 | 0 |
| 7 | -100.4827 | -1.4587E+00 | 9.7403E+00 | -5.22031E+01 | 1.805617E+02 | -3.220565E+02 | 2.209903E+02 |
| 11 | -3.2628 | -5.035E-01 | 6.19E-01 | -1.5338E+00 | 5.3121E+00 | -4.2196E+00 | 0 |
| 12 | -45.3328 | -4.151E-01 | -8.226E-01 | 2.5778E+00 | -2.2566E+00 | 5.994E-01 | 0 |
| 16 | -4.2694 | -4.152E-01 | 3.979E-01 | -2.988E-01 | 1.338E-01 | -2.91E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.062 | mm | 0.0045 | printed | text |
| ttl | distance from surface 1 to the image plane |  | 2.86 | mm | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space at f/2.4, points at 0, 18, 30 and 35 degrees are blurred over 0.6, 2.9, 2.7, 3.9
  micrometers rms.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Wafer lens of six parts, 1.902 mm f/2.4, 72 degrees, example 2

- lens: US9366848B2/table-2a
- source: US9366848B2
- example: Tables 2A and 2B, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.902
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
| 1 | 0.873 | 0.212 | 1.511 / 57 | lens 1, face 1, asphere |
| 2 | infinity | 0 | air | lens 1, face 2 |
| 3 | infinity | 0 | air | aperture stop |
| 4 | infinity | 0.3 | 1.517 / 63 | glass plate 420(1) |
| 5 | infinity | 0.02 | 1.595 / 30 | lens 2, face 1 |
| 6 | 4.531 | 0.25 | air | lens 2, face 2, asphere |
| 7 | -1.793 | 0.02 | 1.595 / 30 | lens 3, face 1, asphere |
| 8 | infinity | 0 | air | lens 3, face 2 |
| 9 | infinity | 0.3 | 1.517 / 63 | glass plate 420(2) |
| 10 | infinity | 0.35 | 1.520 / 50 | lens 4, face 1 |
| 11 | -0.49 | 0.03 | air | lens 4, face 2, asphere |
| 12 | -15 | 0.02 | 1.520 / 50 | lens 5, face 1, asphere |
| 13 | infinity | 0 | air | lens 5, face 2 |
| 14 | infinity | 0.3 | 1.517 / 63 | glass plate 420(3) |
| 15 | infinity | 0.02 | 1.520 / 50 | lens 6, face 1 |
| 16 | 0.586 | 0.383 | air | lens 6, face 2, asphere |
| 17 | infinity | 0.4 | 1.517 / 63 | cover glass 440 |
| 18 | infinity | 0.04 | air | Gap |

Materials are index / Abbe number: 1.517 is glass, the others are plastics.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.9365 | 1.608E-01 | 9.143E-01 | -5.9352E+00 | 3.09975E+01 | -6.29746E+01 | 0 |
| 6 | -2.8798 | 2.217E-01 | -8.85E-01 | 1.30059E+01 | -5.98018E+01 | 9.91694E+01 | 0 |
| 7 | -71.4806 | -1.8068E+00 | 1.2245E+01 | -7.401E+01 | 2.744615E+02 | -4.80428E+02 | 1.966328E+02 |
| 11 | -3.8944 | -7.278E-01 | 9.183E-01 | -1.134E+00 | 6.4505E+00 | -6.6272E+00 | 0 |
| 12 | 0 | -3.916E-01 | -6.202E-01 | 2.634E+00 | -2.6121E+00 | 7.947E-01 | 0 |
| 16 | -6.5687 | -3.579E-01 | 3.852E-01 | -3.852E-01 | 2.154E-01 | -5.21E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.902 | mm | 0.0045 | printed | text |
| ttl | distance from surface 1 to the image plane |  | 2.65 | mm | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Three misprints in Table 2B corrected: the term with r^10 of 432(5, 1) is printed "-206121" and
  taken as -2.6121; the term with r^6 of 432(6, 2) is printed ".03852" and taken as 0.3852; the term
  with r^14 of 432(4, 2) is printed 196.6328, the number of the line above, and taken as 0, as in
  Table 1B. Only with all three the light at 35 degrees meets within 0.003 mm; with any of them as
  printed it is spread over 0.06 mm and more.
- Traced in space at f/2.4, points at 0, 18, 30 and 35 degrees are blurred over 0.9, 1.0, 1.6, 2.7
  micrometers rms.
- The table was read by an AI from the text of the patent and traced before it was taken.

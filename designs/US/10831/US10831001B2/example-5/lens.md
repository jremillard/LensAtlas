# Endoscope objective, 3 elements, field 140 degrees

- lens: US10831001B2/example-5
- source: US10831001B2
- example: Example 5, tables 9 and 10 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 70.0
- wavelength_um: 0.5876
- reading: AI

## Description

A very small three-lens objective by Nalux for endoscopes, with an aspheric surface on both sides of
each lens. The outer diameter is about 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.37 | 0.646 | 1.5094 / 55.9 | asphere |
| 2 | 0.418 | 0.0551 | air | asphere |
| 3 | 0.599 | 0.414 | 1.6141 / 25.3 | asphere |
| 4 | 0.497 | 0.0172 | air | asphere |
| 5 | infinity | 0.01 | air | stop |
| 6 | 0.491 | 0.278 | 1.5312 / 56.0 | asphere |
| 7 | -0.347 | 0.495 | air | asphere |
| 8 | infinity | 0.405 | 1.5168 / 64.2 | cover glass |
| 9 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4.84702E-03 | 0 | 0 |
| 2 | 0.19993 | 7.04131E-01 | 4.1756E+00 | 1.62611E+02 |
| 3 | 0.286716 | 9.89624E-02 | 2.87921E+00 | 1.55383E+02 |
| 4 | 0 | -9.11152E-01 | 2.82214E+01 | 1.11159E+04 |
| 6 | 0 | -5.44029E+00 | -4.53114E+01 | 9.46614E+03 |
| 7 | -0.0963864 | 5.31601E-01 | -4.6243E+00 | 3.50228E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.1 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

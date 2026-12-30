# Endoscope objective, 3 elements, field 140 degrees

- lens: US10831001B2/example-6
- source: US10831001B2
- example: Example 6, tables 11 and 12 in text.md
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
| 1 | 4.15 | 0.344 | 1.5312 / 56.0 | asphere |
| 2 | 0.437 | 0.0645 | air | asphere |
| 3 | 0.417 | 0.406 | 1.6141 / 25.3 | asphere |
| 4 | 1.05 | 0.105 | air | asphere |
| 5 | infinity | 0.01 | air | stop |
| 6 | 0.836 | 0.384 | 1.5312 / 56.0 | asphere |
| 7 | -0.531 | 0.25 | air | asphere |
| 8 | infinity | 0.405 | 1.5168 / 64.2 | cover glass |
| 9 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -7.27996E-02 | -6.94666E-02 | -9.01558E-03 |
| 2 | 1.03807 | -1.4535E+00 | -6.07744E+00 | -3.16691E+01 |
| 3 | -0.358914 | -3.38606E+00 | -1.44576E+01 | 1.61369E+01 |
| 4 | 0 | -2.33153E+01 | 4.56523E+02 | -6.35747E+03 |
| 6 | 0 | -4.73363E-01 | -7.94867E+03 | 1.52276E+06 |
| 7 | 0.687836 | -5.93511E+00 | 2.12821E+01 | 3.74694E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.1 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

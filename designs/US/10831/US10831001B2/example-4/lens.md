# Endoscope objective, 3 elements, field 140 degrees

- lens: US10831001B2/example-4
- source: US10831001B2
- example: Example 4, tables 7 and 8 in text.md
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
| 1 | -3 | 0.25 | 1.5312 / 56.0 |  |
| 2 | 0.514 | 0.125 | air | asphere |
| 3 | 0.553 | 0.599 | 1.6141 / 25.3 | asphere |
| 4 | 0.677 | 0.112 | air | asphere |
| 5 | infinity | 0.01 | air | stop |
| 6 | 0.998 | 0.263 | 1.5312 / 56.0 | asphere |
| 7 | -0.371 | 0.484 | air | asphere |
| 8 | infinity | 0.405 | 1.5168 / 64.2 | cover glass |
| 9 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | 0.127534 | -5.11739E-03 |
| 3 | -0.97185 | 2.68582E-01 |
| 4 | 0 | -8.19885E-01 |
| 6 | 0 | -6.5217E+00 |
| 7 | 0.341833 | -1.39959E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.1 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

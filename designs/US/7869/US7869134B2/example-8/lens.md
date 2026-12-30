# Zoom lens, 5 elements

- lens: US7869134B2/example-8
- source: US7869134B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
lens system and digital apparatus". It has 5 elements and 6 aspheric surfaces. The patent prints no focal length; the table gives 4.51 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 4 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.949 | 0.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 5.617 | 2.017 | 1.5834 / 30.23 | element 2 |
| 3 | 21.591 | 7.87 | air | asphere |
| 4 | infinity | 0.1 | air | stop |
| 5 | 3.15 | 2.192 | 1.85 / 40.04 | element 3, asphere |
| 6 | -6.648 | 0.807 | 1.84666 / 23.82 | element 4 |
| 7 | 3.698 | 1.4 | air | asphere |
| 8 | -23.875 | 1.589 | 1.5834 / 30.23 | element 5, asphere |
| 9 | -4.277 | 2.73 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.19E-03 | -6.14E-05 | 3.29E-06 |
| 3 | 0 | 3.27E-04 | -1.11E-04 | 1.23E-05 |
| 5 | 0 | -2.89E-04 | -2.87E-04 | 1.83E-04 |
| 7 | 0 | 1.22E-02 | 1.27E-03 | 6.15E-04 |
| 8 | 0 | 1.13E-03 | -2.7E-04 | 2.04E-05 |
| 9 | 0 | 5.08E-03 | -2.17E-04 | -5.6E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.09 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.51 mm follows from the table.

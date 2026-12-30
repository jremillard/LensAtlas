# Zoom lens, 6 elements

- lens: US7869134B2/example-9
- source: US7869134B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 6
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
lens system and digital apparatus". It has 6 elements and 3 aspheric surfaces. The patent prints no focal length; the table gives 3.781 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.783 | 0.5 | 1.7545 / 51.57 | element 1 |
| 2 | 3.794 | 1.598 | air |  |
| 3 | -52.859 | 0.5 | 1.7545 / 51.57 | element 2 |
| 4 | 7.987 | 0.1 | air |  |
| 5 | 5.381 | 1.058 | 1.7985 / 22.6 | element 3 |
| 6 | 14.015 | 5.036 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 3.948 | 2.034 | 1.85 / 40.04 | element 4, asphere |
| 9 | -2.663 | 2 | 1.72176 / 25.48 | element 5 |
| 10 | 5.014 | 1.224 | air | asphere |
| 11 | 440.397 | 1.271 | 1.80518 / 25.43 | element 6 |
| 12 | -8.752 | 2.218 | air | asphere |
| 13 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.82E-03 | -2.08E-04 | -2.14E-05 |
| 10 | 0 | 9.91E-03 | 4.55E-04 | 2.67E-04 |
| 12 | 0 | 2.24E-03 | -2.37E-04 | 1.61E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.076 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.781 mm follows from the table.

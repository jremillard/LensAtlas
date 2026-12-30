# Zoom lens, 4 elements

- lens: US7869134B2/example-5
- source: US7869134B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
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
lens system and digital apparatus". It has 4 elements and 8 aspheric surfaces. The patent prints no focal length; the table gives 4.482 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.521 | 0.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 12.056 | 3.002 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 2.239 | 1.576 | 1.58913 / 61.25 | element 2, asphere |
| 5 | -2.88 | 0.63 | air | asphere |
| 6 | -19.734 | 0.8 | 1.80518 / 25.43 | element 3, asphere |
| 7 | 2.053 | 1.042 | air | asphere |
| 8 | 125.784 | 1.655 | 1.5834 / 30.23 | element 4, asphere |
| 9 | -4.91 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.5168 / 64.12 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.9E-03 | -2.62E-03 | 9.73E-04 | 0 |
| 2 | 0 | 3.32E-03 | -5.19E-03 | 2.73E-03 | 0 |
| 4 | 0 | -1.17E-02 | -1.5E-03 | -5.02E-03 | 0 |
| 5 | 0 | 2.91E-02 | -2.7E-02 | 1.24E-02 | 0 |
| 6 | 0 | -2.81E-03 | -5.97E-02 | 4.34E-02 | 0 |
| 7 | 0 | -1.56E-02 | -3.18E-02 | 2.32E-02 | 0 |
| 8 | 0 | -5.53E-03 | 3.04E-03 | -2.92E-04 | 0 |
| 9 | 0 | -3E-01 | -3.27E-03 | 4.61E-04 | 1.92E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.09 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.482 mm follows from the table.

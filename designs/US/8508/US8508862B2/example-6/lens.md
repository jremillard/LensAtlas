# Optical disc lens or collimator, 4 elements, 4.41 mm

- lens: US8508862B2/example-6
- source: US8508862B2
- example: Example 6, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.41
- f_number: not given
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Fujifilm Corporation from the patent "Image pickup lens and
image pickup apparatus". It has 4 elements and 2 aspheric surfaces. The focal length is 4.41 mm,
with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200 | 0.9 | 1.48749 / 70.2 | element 1 |
| 2 | 2.5907 | 2.792 | air |  |
| 3 | infinity | 2.187 | air | stop |
| 4 | 8.0847 | 3 | 1.864 / 40.6 | element 2, asphere |
| 5 | -5.7337 | 0.571 | air | asphere |
| 6 | -15.1508 | 1.5 | 1.92286 / 18.9 | element 3 |
| 7 | 7.3593 | 2 | 1.51823 / 59 | element 4 |
| 8 | -6.5795 | 5.556 | air |  |
| 9 | infinity | 0.45 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -4.34361362 | -4.232696615E-03 | 7.072232873E-03 | -3.018643254E-03 | -6.42487616E-04 | 1.622824097E-03 | -7.962610231E-04 | 1.756520284E-04 |
| 5 | -9.647964969 | -8.152648161E-04 | -6.69536287E-03 | 4.426437184E-03 | -5.336337911E-04 | -1.429284868E-03 | 1.181065962E-03 | -3.68826063E-04 |

| surface | A10 |
|---|---|
| 4 | -1.474234856E-05 |
| 5 | 4.324574741E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.41 | mm | 0.0176 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.

# Camera lens, 6 elements, 4.63 mm

- lens: US9383555B2/example-11
- source: US9383555B2
- example: Example 11, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 4.63 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.3017 | 1.00005 | 1.5891 / 61.1 | element 1 |
| 2 | 3.262 | 1.66835 | air |  |
| 3 | 9.6106 | 3.00019 | 1.883 / 40.8 | element 2 |
| 4 | -5.502 | 0.00002 | air |  |
| 5 | infinity | 0.70002 | air | stop |
| 6 | -4.6259 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 7.0221 | 0.15 | air | asphere |
| 8 | 3.8083 | 2.30004 | 1.5339 / 56 | element 4, asphere |
| 9 | -3.8264 | 0.2 | air |  |
| 10 | -50 | 1.80007 | 1.5339 / 56 | element 5, asphere |
| 11 | -11.0661 | 0.6 | air | asphere |
| 12 | -10.8159 | 0.7 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 3.1 | air |  |
| 14 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.38183 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 6.9491169E-03 | -1.1665683E-03 | 3.8658669E-04 | -8.5694348E-04 | -1.6694382E-04 | 3.6667459E-05 | 1.5605668E-05 | 8.6704854E-06 |
| 7 | -1 | 3.7977043E-03 | -1.41381E-03 | -2.9945546E-03 | 6.6171399E-04 | 2.2575915E-04 | -2.4805027E-04 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | -7.589321E-05 | -6.3761889E-03 | 4.183797E-04 | -2.5203552E-04 | -7.4024389E-05 | 2.2513143E-05 | 3.6260881E-06 | -1.6287053E-05 |
| 10 | -1 | 1.4783705E-03 | 4.1839284E-03 | 2.8847223E-04 | -1.6528467E-04 | -4.7066044E-05 | 7.3698993E-05 | 0 | 0 |
| 11 | -1 | -4.1870275E-03 | 8.7774782E-03 | 1.1809445E-03 | -2.1519802E-03 | -8.9626218E-04 | 3.7362965E-04 | 0 | 0 |
| 12 | -1 | -1.709039E-02 | 1.5572234E-02 | -5.5835232E-03 | -1.6456988E-03 | -2.2668273E-04 | 1.3207277E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

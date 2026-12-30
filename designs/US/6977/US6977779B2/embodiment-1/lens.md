# Phone camera lens of three plastic lenses, 4 mm, f/3.5, embodiment 1

- lens: US6977779B2/embodiment-1
- source: US6977779B2
- example: Embodiment 1 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 3.5
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Fujinon Corporation from the patent "Imaging lens". It has 4 elements and 6
aspheric surfaces. The focal length is 4 mm at f/3.5, with a half field of 32.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1436 | air | stop |
| 2 | 4.0645 | 0.957 | 1.5311 / 55.5 | element 1, asphere |
| 3 | -1.6928 | 0.5835 | air | asphere |
| 4 | -0.738 | 1.0193 | 1.5836 / 30.2 | element 2, asphere |
| 5 | -1.5562 | 0.4734 | air | asphere |
| 6 | 2.7643 | 1.4687 | 1.5311 / 55.5 | element 3, asphere |
| 7 | 4.5084 | 1.1161 | air | asphere |
| 8 | infinity | 0.558 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | 0.0958 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.01914 | -8.1536E-03 | -4.0794E-02 | -6.6396E-03 | -1.6162E-01 | -2.3711E-04 | 1.7511E-01 | -6.3206E-06 | -1.5875E-01 |
| 3 | 0.1404 | 7.0975E-03 | -9.1766E-02 | -5.6133E-04 | -2.4454E-02 | 1.2952E-04 | 4.773E-02 | 2.2237E-05 | -3.0505E-02 |
| 4 | -1.28789 | -9.5074E-04 | -7.9996E-02 | -1.5478E-03 | 2.8384E-01 | -1.3309E-03 | -1.3774E-01 | -1.7186E-04 | 2.5106E-02 |
| 5 | -6.5281 | -1.7672E-02 | -1.1385E-01 | -4.9264E-03 | 1.3833E-01 | -4.8065E-04 | -3.7645E-02 | 4.451E-04 | 3.7511E-03 |
| 6 | -0.00705 | -2.3527E-02 | -1.3241E-02 | -1.6968E-03 | 4.8154E-04 | 3.287E-04 | 6.6517E-05 | -2.9606E-05 | -3.7165E-05 |
| 7 | -0.04287 | -2.5106E-02 | -7.0775E-03 | -1.9717E-03 | -4.1349E-04 | 8.5663E-05 | 1.5066E-04 | 7.1274E-05 | -4.8522E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.0958 | mm | 0.04 | printed | Embodiment 1 in text.md |
| ratio | focal length of the lens divided by that of the first element |  | 1.68 |  | 0.006 | printed | the table of the conditions in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K in the patent stands in 1 - K c² r²; here it is the usual conic constant, the printed number
  minus 1.
- The aspheric terms have odd powers too.
- The cover plate is printed without an Abbe number; 64.2 (BK7) is used.
- The table was read by an AI from the text of the patent and traced before it was taken.

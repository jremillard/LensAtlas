# Endoscope objective, 10 elements, 1.442 mm

- lens: US10842360B2/example-1
- source: US10842360B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.4226 to 1.4421
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Objective optical system". It has 10 elements
and 2 aspheric surfaces. The focal length is 1.442 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | d5 | d10 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1.4421 | not given | not given | 60 | 0.21 | 0.72 | 0.018045 |
| 2 | 1.4226 | not given | not given | 31 | 0.68 | 0.25 | 0.015783 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9142 | 0.4 | 1.81078 / 40.88 | element 1, asphere |
| 2 | 1.0606 | 0.84 | air | asphere |
| 3 | -18.377 | 0.5 | 2.01169 / 28.27 | element 2 |
| 4 | 2.634 | 1.2 | 1.85504 / 23.78 | element 3 |
| 5 | -8.532 | d5 | air |  |
| 6 | infinity | 0.3 | 1.523 / 65.13 |  |
| 7 | infinity | 0.03 | air |  |
| 8 | infinity | 0.11 | air | stop |
| 9 | infinity | 0.35 | 1.65425 / 58.55 | element 4 |
| 10 | -35.645 | d10 | air |  |
| 11 | infinity | 0.4 | 2.01169 / 28.27 | element 5 |
| 12 | 9.972 | 0.78 | 1.80642 / 34.97 | element 6 |
| 13 | -3.375 | 0.08 | air |  |
| 14 | 24.688 | 0.9 | 1.73234 / 54.68 | element 7 |
| 15 | -2.782 | 0.53 | 1.93429 / 18.9 | element 8 |
| 16 | -5.625 | 1.2453 | air |  |
| 17 | 3.375 | 1.3 | 1.73234 / 54.68 | element 9 |
| 18 | -3.375 | 0.35 | 2.01169 / 28.27 | element 10 |
| 19 | 8.042 | 0.856 | air |  |
| 20 | infinity | 0.5 | 1.51825 / 64.14 |  |
| 21 | infinity | 0.4 | 1.507 / 63.26 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.803790546 | 7.54607261E-04 | 5.60340795E-04 | -1.85655955E-04 |
| 2 | -0.113771745 | 2.51411174E-03 | -7.25176861E-04 | 4.59260377E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.4421 | mm | 0.00577 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.4226 | mm | 0.00569 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

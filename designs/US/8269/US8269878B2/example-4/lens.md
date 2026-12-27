# Miniature camera lens, 5 elements, 5.61 mm

- lens: US8269878B2/example-4
- source: US8269878B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.61
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 5 elements and 9 aspheric surfaces. The focal length
is 5.61 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.33 | air | stop |
| 2 | 2.554 | 1.03 | 1.5447 / 56.2 | element 1 |
| 3 | -29.139 | 0.06 | air | asphere |
| 4 | 4.187 | 0.4 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.024 | 0.8 | air | asphere |
| 6 | -9.133 | 0.76 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -3.158 | 0.51 | air | asphere |
| 8 | -3.098 | 0.83 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.858 | 0.9 | air | asphere |
| 10 | -14.682 | 0.5 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 2.213 | 0.6 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.361795 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -31 | 1.668E-02 | -1.4116E-03 | 1.7823E-03 | 4.5256E-05 | -3.2581E-04 | 3.1983E-04 |
| 4 | -3.553 | -3.6923E-02 | 1.5093E-02 | -7.6225E-03 | 3.5689E-03 | -8.2534E-04 | 9.0528E-05 |
| 5 | -4.5968 | -7.9084E-03 | 1.2894E-02 | -8.287E-03 | 5.5697E-03 | -1.8973E-03 | 2.6203E-04 |
| 6 | 28.911 | -9.1254E-03 | -7.0032E-03 | 3.8774E-03 | -6.2823E-04 | 1.375E-04 | 8.2812E-05 |
| 7 | -9.2136 | -2.1808E-02 | -9.9771E-04 | 1.3069E-05 | 7.0065E-05 | 3.2811E-05 | 1.0138E-05 |
| 8 | -11.688 | 2.3875E-03 | 7.8342E-04 | 2.0442E-04 | 1.54E-05 | -2.394E-06 | -1.116E-06 |
| 9 | -6.3403 | -2.9088E-02 | 1.3318E-02 | -2.7984E-03 | 3.929E-04 | -7.68E-06 | -2.388E-06 |
| 10 | 10.262 | -5.2401E-02 | 1.0923E-02 | -5.5106E-04 | -1.9886E-04 | 3.828E-05 | -1.951E-06 |
| 11 | -10.7709 | -3.1957E-02 | 6.1905E-03 | -9.1975E-04 | 8.1571E-05 | -4.501E-06 | 1.24E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.61 | mm | 0.0224 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.36 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.

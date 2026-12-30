# Projection zoom lens, 13 elements, 14 to 17.08 mm, f/1.63 to 1.72

- lens: US8213091B2/example-2
- source: US8213091B2
- example: Example 2, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 17.08
- f_number: 1.63 to 1.72
- half_field_deg: 36.75
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Wide-angle projection zoom lens and projection
display device". It has 13 elements with 2 aspheric surfaces. The focal length is 14 to 17.08 mm at
f/1.63 to 1.72, with a half field of 36.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.63 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 | d18 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14 | 1.63 | 36.75 | 15.75 | 1.91 | 14.93 | 1 | -0.03986687 |
| 2 | not given | not given | not given | 11.91 | 2.99 | 14.31 | 4.39 | -0.07485029 |
| 3 | 17.08 | 1.72 | not given | 8.14 | 4.34 | 12.85 | 8.26 | -0.1096163 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.524 / 59.8 | plane plate |
| 2 | infinity | 1.5 | air |  |
| 3 | -36.855 | 5 | 1.491 / 57.5 | asphere |
| 4 | -72.883 | 7.88 | air | asphere |
| 5 | 115.246 | 1.8 | 1.6398 / 34.5 |  |
| 6 | 18.467 | 9.09 | air |  |
| 7 | -43.42 | 1.6 | 1.4875 / 70.2 |  |
| 8 | 118.859 | 2.45 | air |  |
| 9 | 120.934 | 3.42 | 1.8467 / 23.8 |  |
| 10 | -98.434 | d10 | air |  |
| 11 | 216.142 | 2.64 | 1.4875 / 70.2 |  |
| 12 | -115.455 | 0.3 | air |  |
| 13 | 28.343 | 5.04 | 1.713 / 53.9 |  |
| 14 | -186.288 | d14 | air |  |
| 15 | -196.959 | 1.2 | 1.603 / 65.5 |  |
| 16 | 20.414 | 1.99 | air |  |
| 17 | 68.664 | 2.46 | 1.7495 / 35.3 |  |
| 18 | -670.398 | d18 | air |  |
| 19 | -309.68 | 1.2 | 1.8467 / 23.8 |  |
| 20 | 41.768 | 0.79 | air |  |
| 21 | 93.089 | 8.65 | 1.497 / 81.6 |  |
| 22 | -13.38 | 1.4 | 1.834 / 37.2 |  |
| 23 | -29.009 | 0.3 | air |  |
| 24 | -176.416 | 6.68 | 1.4875 / 70.2 |  |
| 25 | -21.869 | d25 | air |  |
| 26 | 44.732 | 4.74 | 1.713 / 53.9 |  |
| 27 | -306.885 | 15.5 | air |  |
| 28 | infinity | 24.1 | 1.5163 / 64.1 | plane plate |
| 29 | infinity | d29 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -16.509394 | 5.109214E-05 | -1.177237E-07 | 2.467183E-10 | -3.375921E-13 | 2.795678E-16 | -9.641889E-20 |
| 4 | -68.411162 | 6.70824E-05 | -1.34481E-07 | 2.867155E-10 | -4.646286E-13 | 6.840195E-16 | -5.411548E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | Table 2 |
| f_3 | focal length | position 3 | 17.08 | mm | 0.0683 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the parallel plate Q1, Q2 in front of the lens. Surface n of the patent is
  surface n+2 here.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.

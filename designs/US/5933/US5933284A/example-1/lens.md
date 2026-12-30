# Zoom lens, 5 elements, 24.6 to 46.7 mm, f/4.1 to 7.8

- lens: US5933284A/example-1
- source: US5933284A
- example: Example 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.6 to 46.7
- f_number: 4.1 to 7.8
- half_field_deg: 34.15 to 20.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 5 elements and 4 aspheric
surfaces. The focal length is 24.6 to 46.7 mm at f/4.1 to 7.8, with a half field of 34.15 to 20.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.1 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 24.6 | 4.1 | 34.15 | 6.7 | 5.7 |
| 2 | 33.9 | 5.7 | 26.95 | 3.46 | 14.7 |
| 3 | 46.7 | 7.8 | 20.4 | 1.1 | 27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.134 | 1.5 | 1.54814 / 45.8 | element 1 |
| 2 | 11.591 | 1.9 | air |  |
| 3 | -13.355 | 0.7 | 1.80518 / 25.4 | element 2 |
| 4 | -57.507 | 2.5 | air |  |
| 5 | 19.365 | 3 | 1.58313 / 59.5 | element 3, asphere |
| 6 | -10.632 | d6 | air | asphere |
| 7 | -36.638 | 2 | 1.497 / 55.8 | element 4, asphere |
| 8 | -37.4 | 5.02 | air | asphere |
| 9 | -7.821 | 1.1 | 1.72916 / 54.7 | element 5 |
| 10 | -22.153 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.5559E-04 | -1.59678E-05 | 5.85032E-07 | -4.68799E-08 |
| 6 | 0 | -4.98895E-05 | -1.38253E-05 | 6.15923E-07 | -4.01522E-08 |
| 7 | 0 | 2.07113E-04 | 7.66979E-06 | -2.49047E-07 | 3.08102E-09 |
| 8 | 0 | 8.23996E-05 | 5.53243E-06 | -1.43795E-07 | 1.51245E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.6 | mm | 0.0984 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 5.7 | mm | 0.1476 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 33.9 | mm | 0.136 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 14.7 | mm | 0.2034 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 46.7 | mm | 0.187 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 27 | mm | 0.2802 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the term A4 of surface 5 is -3.55590E-4, the text has lost the minus sign.
  With it the light meets in one point on the axis at all three positions; without it the light
  spreads over more than 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

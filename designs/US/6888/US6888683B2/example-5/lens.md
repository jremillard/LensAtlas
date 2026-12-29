# Zoom lens, 7 elements, 6.1 to 16 mm, f/2.88 to 4.9

- lens: US6888683B2/example-5
- source: US6888683B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.1 to 16
- f_number: 2.88 to 4.9
- half_field_deg: 36.7 to 15.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera". It has 7 elements and
3 aspheric surfaces. The focal length is 6.1 to 16 mm at f/2.88 to 4.9, with a half field of 36.7 to
15.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.1 | 2.88 | 36.7 | 14.82 | 3.59 | 1.42 | 1.668355 |
| 2 | 10.73 | not given | not given | 6.24 | 4.42 | 6.63 | 1.661964 |
| 3 | 16 | 4.9 | 15.9 | 2.3 | 3.53 | 13.57 | 1.63704 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.811 | 1.5 | 1.80238 / 40.8 | element 1 |
| 2 | 5.004 | 2.07 | air | asphere |
| 3 | 9.524 | 2.3 | 1.846659 / 23.8 | element 2 |
| 4 | 28.731 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 7.333 | 1.91 | 1.696797 / 55.5 | element 3 |
| 7 | -60.009 | 0.69 | air |  |
| 8 | 15.085 | 2.2 | 1.74013 / 49.2 | element 4, asphere |
| 9 | -8.363 | 0.9 | 1.698947 / 30.1 | element 5 |
| 10 | 5.298 | d10 | air |  |
| 11 | 56.392 | 1.6 | 1.48749 / 70.2 | element 6 |
| 12 | -27.331 | d12 | air |  |
| 13 | 18 | 1.8 | 1.48749 / 70.2 | element 7, asphere |
| 14 | -34.395 | 1.5 | air |  |
| 15 | infinity | 3.23 | 1.51633 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.42414 | 7.23759E-04 | -2.08045E-06 | -2.8283E-08 | -6.04235E-10 |
| 8 | 3.27853 | -6.89163E-04 | -1.61482E-05 | 7.84009E-07 | -9.00555E-08 |
| 13 | -4.09797 | -8.85731E-06 | 4.95899E-06 | -1.47591E-07 | 1.43418E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 10.73 | mm | 0.0429 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

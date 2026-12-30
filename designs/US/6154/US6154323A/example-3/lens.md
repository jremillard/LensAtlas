# Compact zoom with a diffractive surface, 39.34 to 126.05 mm, example 3

- lens: US6154323A/example-3
- source: US6154323A
- example: Example 3, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.34 to 126.05
- f_number: 3.65 to 11.69
- half_field_deg: 28.18 to 9.72
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact film cameras, by Olympus. It has a front group that gathers light and a rear
group that spreads it, and only the space between them changes. One surface carries a fine
diffractive pattern, whose color error has the opposite sign of that of glass, so that few elements
are enough.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive surface is written as in the patent: a layer without thickness that has the index
  1001 at the d line (587.6 nm) and an Abbe number of -3.45. At another wavelength its index minus 1
  grows in proportion to the wavelength.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 |
|---|---|---|---|---|---|
| 1 | 39.34 | 3.65 | 28.18 | 17.15925 | 8.5 |
| 2 | 75 | 6.96 | 15.95 | 6.8199 | 41.74 |
| 3 | 126.05 | 11.69 | 9.72 | 2.2 | 89.33 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.41476 | 2.5 | 1.76182 / 26.52 | element 1, asphere |
| 2 | 15.01391 | 3.4823 | air | asphere |
| 3 | 113.23865 | 3.74298 | 1.56883 / 56.36 | element 2 |
| 4 | -12.68605 | 1.7 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -46.65734 | 3.2 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -21.98569 | 0 | 1001 / -3.45 | diffractive element, asphere |
| 8 | -21.98589 | 4.08749 | air | asphere |
| 9 | -11.23818 | 1 | 1.6485 / 53.02 | element 4 |
| 10 | -82.2886 | d10 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.00588E-04 | -2.41492E-06 | 2.90371E-08 | -2.19237E-10 | 4.57978E-15 | 0 |
| 2 | 0 | -2.7163E-04 | -2.35047E-06 | 4.79973E-08 | 2.03907E-11 | -3.91188E-12 | 0 |
| 6 | -2.36191 | 6.49006E-05 | 2.93084E-07 | -5.4219E-08 | 1.39535E-09 | -1.39629E-11 | 5.26702E-14 |
| 7 | 0 | -2.31838E-05 | 1.66119E-06 | -9.1637E-08 | 1.8039E-09 | -1.60926E-11 | 5.56519E-14 |
| 8 | 0 | -2.31763E-05 | 1.66113E-06 | -9.16378E-08 | 1.8039E-09 | -1.60926E-11 | 5.56512E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.34 | mm | 0.157 | printed | table |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.5 | mm | 0.157 | printed | table |
| f_2 | focal length | position 2 | 75 | mm | 0.3 | printed | table |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.74 | mm | 0.3 | printed | table |
| f_3 | focal length | position 3 | 126.05 | mm | 0.504 | printed | table |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 89.33 | mm | 0.504 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The power of the diffractive layer is 1000 times the small difference of the curvatures of its two
  sides. The last printed digit of these radii changes the focal length by some tenths of a percent,
  so small differences from the printed values are due to rounding.
- The table was read by an AI from the text of the patent and traced before it was taken.

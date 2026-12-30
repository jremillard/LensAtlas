# Zoom lens, 9 elements, 29.019 to 81.996 mm, f/3.68 to 10.4

- lens: US5596453A/table-1
- source: US5596453A
- example: Table 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.019 to 81.996
- f_number: 3.68 to 10.4
- half_field_deg: 37.205 to 14.84
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Wide-angle zoom lens". It has 9
elements and 2 aspheric surfaces. The focal length is 29.019 to 81.996 mm at f/3.68 to 10.4, with a
half field of 37.205 to 14.84 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 29.019 | 3.68 | 37.205 | 10.6 | 8.5 |
| 2 | 81.996 | 10.4 | 14.84 | 2.51 | 60.59 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.208 | 2.3 | 1.56732 / 42.84 | element 1 |
| 2 | 156.5 | 0.8 | air |  |
| 3 | -30.935 | 3.5 | 1.834 / 37.34 | element 2 |
| 4 | 9.811 | 0.5 | air |  |
| 5 | 15.649 | 5.47 | 1.69895 / 30.05 | element 3 |
| 6 | -40.881 | 0.1 | air |  |
| 7 | 41.689 | 3.46 | 1.497 / 81.61 | element 4 |
| 8 | -7.705 | 2.96 | 1.834 / 37.34 | element 5 |
| 9 | -14.323 | 0.1 | air |  |
| 10 | -40.155 | 1.92 | 1.5168 / 64.2 | element 6 |
| 11 | -11.908 | 1 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -38.268 | 3.15 | 1.73077 / 37.99 | element 7, asphere |
| 14 | -15.851 | 1.54 | air | asphere |
| 15 | -11.334 | 1.4 | 1.72 / 50.34 | element 8 |
| 16 | -19.92 | 2.4 | air |  |
| 17 | -11.109 | 1.3 | 1.713 / 53.94 | element 9 |
| 18 | -78.834 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -3.1500887163 | 3.884590714936E-05 | 2.067380684665E-06 | -2.026593446969E-08 | 4.096659823929E-11 |
| 14 | 0.263313887 | 2.102250849514E-06 | 1.033128832532E-06 | 7.292045008095E-09 | -2.371001846681E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.019 | mm | 0.116 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.5 | mm | 0.09 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 81.996 | mm | 0.328 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 60.59 | mm | 0.09 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

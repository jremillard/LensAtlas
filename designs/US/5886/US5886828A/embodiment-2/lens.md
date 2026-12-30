# Zoom lens, embodiment 2

- lens: US5886828A/embodiment-2
- source: US5886828A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.9 to 67.5
- f_number: 1.44 to 1.54
- half_field_deg: 25.6 to 3.375
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Zoom lens system". It has 14
elements and 1 aspheric surface. The focal length is 8.9 to 67.5 mm at f/1.44 to 1.54, with a half
field of 25.6 to 3.375 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 8.9 | 1.44 | 25.6 | 2.89 | 57 | 9.86 | 29.99 |
| 2 | 36.375 | not given | not given | 43.12 | 16.77 | 6.01 | 33.85 |
| 3 | 67.5 | 1.54 | 3.375 | 53.89 | 6 | 7.4 | 32.46 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.597 | 3 | 1.80518 / 25.46 | element 1 |
| 2 | 77.142 | 7.97 | 1.48 / 71.41 | element 2 |
| 3 | -237.861 | 0.1 | air |  |
| 4 | 119.703 | 4 | 1.497 / 81.61 | element 3 |
| 5 | 1222.79 | 0.61 | air |  |
| 6 | 43.018 | 5 | 1.48 / 74.12 | element 4 |
| 7 | 59.733 | d7 | air |  |
| 8 | -253.273 | 0.85 | 1.8288 / 35.82 | element 5 |
| 9 | 18.547 | 6 | air |  |
| 10 | -32.892 | 3 | 1.58913 / 61.25 | element 6 |
| 11 | 23.227 | 5.5 | 1.84666 / 23.78 | element 7 |
| 12 | -397.275 | d12 | air |  |
| 13 | infinity | 5 | air | stop |
| 14 | 78.596 | 4 | 1.80518 / 25.46 | element 8 |
| 15 | 268.853 | 2.74 | air |  |
| 16 | -23.844 | 3.48 | 1.66885 / 32.13 | element 9 |
| 17 | 53.526 | 0.1 | air |  |
| 18 | 46.698 | 6.5 | 1.84666 / 23.78 | element 10 |
| 19 | -259.334 | 0.1 | air |  |
| 20 | 37.446 | 6.5 | 1.58918 / 61.25 | element 11 |
| 21 | -56.621 | d21 | air | asphere |
| 22 | 180.833 | 0.85 | 1.80518 / 25.46 | element 12 |
| 23 | 23.684 | 0.85 | air |  |
| 24 | 26.12 | 6.13 | 1.48 / 71.41 | element 13 |
| 25 | -35.338 | 0.1 | air |  |
| 26 | 25.393 | 4.49 | 1.48 / 71.41 | element 14 |
| 27 | 1996.261 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | -31.9542974939 | -9.110618017821E-06 | 7.881080822642E-08 | -2.635666603128E-10 | 3.838177651254E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.9 | mm | 0.0356 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 29.99 | mm | 0.0534 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 33.85 | mm | 0.006 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 67.5 | mm | 0.27 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 32.46 | mm | 0.405 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the aspheric term A8 as -35666603128E-09, with its first digits lost. All other
  terms have 13 digits, so two are missing after "-0.". Tracing at the printed F-numbers needs
  -0.265E-09, so A8 = -0.2635666603128E-09 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.

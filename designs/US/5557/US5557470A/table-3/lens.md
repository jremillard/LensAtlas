# Zoom lens, 14 elements, 36 to 103.1251 mm, f/3.61 to 5.09

- lens: US5557470A/table-3
- source: US5557470A
- example: Table 3 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 103.1251
- f_number: 3.61 to 5.09
- half_field_deg: 32.05 to 11.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements and 1
aspheric surface. The focal length is 36 to 103.1251 mm at f/3.61 to 5.09, with a half field of
32.05 to 11.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.61 | 32.05 | 2.3535 | 15.2403 | 5.8628 | 44.2507 |
| 2 | 62.5001 | not given | not given | 13.2695 | 8.3932 | 3.8932 | 56.7765 |
| 3 | 103.1251 | 5.09 | 11.35 | 22.6872 | 3.3461 | 1.3337 | 67.5832 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.116 | 2.125 | 1.86074 / 23 | element 1 |
| 2 | 54.34 | 8.75 | 1.51823 / 59 | element 2 |
| 3 | -120.729 | 0.125 | air |  |
| 4 | 47.605 | 4.625 | 1.77279 / 49.4 | element 3 |
| 5 | 97.625 | d5 | air |  |
| 6 | 54.092 | 1.5 | 1.7481 / 52.3 | element 4, asphere |
| 7 | 15.608 | 5.5 | air |  |
| 8 | -21.638 | 1.25 | 1.7481 / 52.3 | element 5 |
| 9 | 33.928 | 2.625 | 1.86074 / 23 | element 6 |
| 10 | -1704.216 | 0.125 | air |  |
| 11 | 37.849 | 1.875 | 1.80458 / 25.5 | element 7 |
| 12 | 65.208 | d12 | air |  |
| 13 | 63.467 | 5.5 | 1.64 / 60 | element 8 |
| 14 | -14.767 | 1.25 | 1.80411 / 46.5 | element 9 |
| 15 | -48.912 | d15 | air |  |
| 16 | 18.342 | 6.125 | 1.50137 / 56.5 | element 10 |
| 17 | -36.61 | 3 | 1.79631 / 40.9 | element 11 |
| 18 | 48.315 | 5.125 | air |  |
| 19 | 102.009 | 4.875 | 1.65844 / 50.8 | element 12 |
| 20 | -30.372 | 0.125 | air |  |
| 21 | 98.869 | 3.375 | 1.62041 / 60.1 | element 13 |
| 22 | -48.085 | 3.25 | air |  |
| 23 | -16.963 | 1.25 | 1.80384 / 33.9 | element 14 |
| 24 | -75.942 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 9.076E-07 | -3.311E-08 | 1.608E-10 | -3.345E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 44.2507 | mm | 0.216 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 62.5001 | mm | 0.25 | printed | Table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 56.7765 | mm | 0.3750006 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 103.1251 | mm | 0.413 | printed | Table 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 67.5832 | mm | 0.6187506 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant is printed as 1 for a sphere; K = 0 here.
- The table was read by an AI from the text of the patent and traced before it was taken.

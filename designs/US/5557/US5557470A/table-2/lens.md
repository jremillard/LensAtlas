# Zoom lens, 14 elements, 36.0001 to 103.1247 mm, f/3.58 to 4.71

- lens: US5557470A/table-2
- source: US5557470A
- example: Table 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.0001 to 103.1247
- f_number: 3.58 to 4.71
- half_field_deg: 32.05 to 11.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements and 1
aspheric surface. The focal length is 36.0001 to 103.1247 mm at f/3.58 to 4.71, with a half field of
32.05 to 11.3 degrees. The table gives 3 positions.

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
| 1 | 36.0001 | 3.58 | 32.05 | 2.5903 | 16.0884 | 4.4408 | 40.7956 |
| 2 | 62.5 | not given | not given | 10.5946 | 9.5081 | 3.5345 | 52.3835 |
| 3 | 103.1247 | 4.71 | 11.3 | 17.3498 | 3.9342 | 2.7827 | 61.9974 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.743 | 2.125 | 1.86074 / 23 | element 1 |
| 2 | 66.263 | 7.5 | 1.5168 / 64.1 | element 2 |
| 3 | -139.691 | 0.125 | air |  |
| 4 | 39.816 | 5 | 1.7481 / 52.3 | element 3 |
| 5 | 151.38 | d5 | air |  |
| 6 | 46.679 | 1.5 | 1.67025 / 57.5 | element 4, asphere |
| 7 | 13.384 | 5.5 | air |  |
| 8 | -23.407 | 1.25 | 1.7481 / 52.3 | element 5 |
| 9 | 29.635 | 2.625 | 1.86074 / 23 | element 6 |
| 10 | 104.439 | 0.125 | air |  |
| 11 | 24.557 | 1.875 | 1.80458 / 25.5 | element 7 |
| 12 | 33.346 | d12 | air |  |
| 13 | 33.953 | 5.5 | 1.51835 / 60.3 | element 8 |
| 14 | -16.461 | 1.25 | 1.80384 / 33.9 | element 9 |
| 15 | -32.132 | d15 | air |  |
| 16 | 20.006 | 6.125 | 1.50137 / 56.5 | element 10 |
| 17 | -34.403 | 3 | 1.79631 / 40.9 | element 11 |
| 18 | 40.594 | 5.125 | air |  |
| 19 | 95.867 | 4.875 | 1.65844 / 50.8 | element 12 |
| 20 | -27.662 | 0.125 | air |  |
| 21 | 95.737 | 3.375 | 1.62041 / 60.1 | element 13 |
| 22 | -95.737 | 3.25 | air |  |
| 23 | -17.655 | 1.25 | 1.79668 / 45.4 | element 14 |
| 24 | -61.763 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -5.166E-06 | -4.812E-08 | 2.537E-10 | -9.32E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0001 | mm | 0.144 | printed | Table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.7956 | mm | 0.2160006 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 62.5 | mm | 0.25 | printed | Table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 52.3835 | mm | 0.375 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 103.1247 | mm | 0.412 | printed | Table 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 61.9974 | mm | 0.6187482 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant is printed as 1 for a sphere; K = 0 here.
- The table was read by an AI from the text of the patent and traced before it was taken.

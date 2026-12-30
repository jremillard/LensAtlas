# Zoom lens, 13 elements, 38.794 to 153.22 mm, f/3.91 to 10

- lens: US5678071A/embodiment-1
- source: US5678071A
- example: Table 1, First Embodiment in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: infinity
- focal_length_mm: 38.794 to 153.22
- f_number: 3.91 to 10
- half_field_deg: 29.35 to 8.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system capable of
shifting image". It has 13 elements and 1 aspheric surface. The focal length is 38.794 to 153.22 mm
at f/3.91 to 10, with a half field of 29.35 to 8.3 degrees. The table gives 9 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.794 | 3.91 | 29.35 | 2.135 | 4.406 | 3.129 | 16.801 | 9.059 |
| 2 | 50.738 | not given | not given | 7.237 | 3.686 | 3.849 | 13.134 | 16.462 |
| 3 | 64.003 | not given | not given | 11.049 | 2.965 | 4.57 | 10.496 | 24.124 |
| 4 | 78.314 | not given | not given | 14.272 | 2.245 | 5.29 | 8.586 | 31.635 |
| 5 | 91.993 | not given | not given | 17.179 | 2.047 | 5.488 | 6.731 | 39.11 |
| 6 | 106.381 | not given | not given | 19.984 | 1.849 | 5.686 | 5.172 | 46.377 |
| 7 | 121.461 | not given | not given | 21.698 | 1.651 | 5.883 | 3.905 | 54.446 |
| 8 | 137.092 | not given | not given | 23.463 | 1.454 | 6.081 | 2.813 | 62.267 |
| 9 | 153.22 | 10 | 8.3 | 24.996 | 1.256 | 6.279 | 1.877 | 70.131 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.3723 | 4.02 | 1.48749 / 70.41 | element 1 |
| 2 | -41.3728 | 1.38 | 1.86074 / 23.01 | element 2 |
| 3 | -63.506 | d3 | air |  |
| 4 | -40.8258 | 1.13 | 1.79668 / 45.37 | element 3 |
| 5 | 21.8873 | 0.88 | air |  |
| 6 | 18.8014 | 3.14 | 1.78472 / 25.8 | element 4 |
| 7 | -125.2349 | 1 | air |  |
| 8 | -20.9542 | 1.13 | 1.79668 / 45.37 | element 5 |
| 9 | -221.6481 | d9 | air |  |
| 10 | 437.8482 | 2.13 | 1.5168 / 64.1 | element 6 |
| 11 | -20.1039 | d11 | air |  |
| 12 | infinity | 2.26 | air | stop |
| 13 | -44.4771 | 1.26 | 1.58518 / 30.24 | element 7, asphere |
| 14 | -62.7167 | 0.38 | air |  |
| 15 | 28.0309 | 3.39 | 1.48749 / 70.41 | element 8 |
| 16 | -14.9351 | 1.26 | 1.86074 / 23.01 | element 9 |
| 17 | -24.7823 | 2.01 | air |  |
| 18 | -24.3656 | 1.63 | 1.49108 / 57.57 | element 10 |
| 19 | -20.852 | d19 | air |  |
| 20 | -62.9139 | 3.14 | 1.80458 / 25.5 | element 11 |
| 21 | -22.4198 | 0.25 | air |  |
| 22 | -53.4113 | 1.26 | 1.79668 / 45.37 | element 12 |
| 23 | -214.2797 | 4.27 | air |  |
| 24 | -15.0687 | 1.5 | 1.77279 / 49.45 | element 13 |
| 25 | -828.1507 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.141E-05 | -4.131E-08 | -1.68E-09 | 1.023E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.794 | mm | 0.155 | printed | Table 1, First Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.059 | mm | 0.232764 | printed | Table 1, First Embodiment in text.md |
| f_2 | focal length | position 2 | 50.738 | mm | 0.203 | printed | Table 1, First Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 16.462 | mm | 0.304428 | printed | Table 1, First Embodiment in text.md |
| f_3 | focal length | position 3 | 64.003 | mm | 0.256 | printed | Table 1, First Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 24.124 | mm | 0.384018 | printed | Table 1, First Embodiment in text.md |
| f_4 | focal length | position 4 | 78.314 | mm | 0.313 | printed | Table 1, First Embodiment in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 31.635 | mm | 0.469884 | printed | Table 1, First Embodiment in text.md |
| f_5 | focal length | position 5 | 91.993 | mm | 0.368 | printed | Table 1, First Embodiment in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 39.11 | mm | 0.551958 | printed | Table 1, First Embodiment in text.md |
| f_6 | focal length | position 6 | 106.381 | mm | 0.426 | printed | Table 1, First Embodiment in text.md |
| bf_6 | paraxial focus from the last surface | position 6 | 46.377 | mm | 0.638286 | printed | Table 1, First Embodiment in text.md |
| f_7 | focal length | position 7 | 121.461 | mm | 0.486 | printed | Table 1, First Embodiment in text.md |
| bf_7 | paraxial focus from the last surface | position 7 | 54.446 | mm | 0.728766 | printed | Table 1, First Embodiment in text.md |
| f_8 | focal length | position 8 | 137.092 | mm | 0.548 | printed | Table 1, First Embodiment in text.md |
| bf_8 | paraxial focus from the last surface | position 8 | 62.267 | mm | 0.822552 | printed | Table 1, First Embodiment in text.md |
| f_9 | focal length | position 9 | 153.22 | mm | 0.613 | printed | Table 1, First Embodiment in text.md |
| bf_9 | paraxial focus from the last surface | position 9 | 70.131 | mm | 0.91932 | printed | Table 1, First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: the index of element 22 is printed 1.77279 and taken as 1.79668, the glass
  with the same Abbe number 45.37 in the same table; the thickness of the first lens is printed 4.62
  and taken as 4.02. With both, the nine focal lengths and nine image distances agree with the
  printed ones within 0.02 %.
- The table was read by an AI from the text of the patent and traced before it was taken.

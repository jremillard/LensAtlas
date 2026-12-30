# Wide-angle lens for full-frame cine cameras, 15 elements, 24.8 mm, f/1.7

- lens: US11143848B2/embodiment-1
- source: US11143848B2
- example: Embodiment 1, tables 6A and 6B in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 24.76
- f_number: 1.7
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: AI

## Description

A fixed focal length lens from a patent of Austrian Capital Management GmbH for film cameras with a
full-frame sensor. The text gives a focal length of about 25 mm and the F-number 1.7. Two or three
spaces change for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d8 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 24.76 | 1.7 | 41.1 | infinity | 0.302 | 2.895 | 1.46 |
| 2 | 24.59 | not given | not given | 1787.78 | 0.75 | 2.383 | 1.523 |
| 3 | 24.22 | not given | not given | 487.43 | 1.734 | 1.094 | 1.829 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.452 | 6.748 | 1.538 / 74.7 | asphere |
| 2 | 31.934 | 18.82 | air |  |
| 3 | -1065.096 | 3.49 | 1.816 / 46.6 | asphere |
| 4 | 45.167 | 14.867 | air |  |
| 5 | -52.201 | 6.7 | 1.697 / 55.5 |  |
| 6 | -90.53 | 0.25 | air |  |
| 7 | -1088.862 | 5.044 | 1.738 / 32.3 |  |
| 8 | -167.588 | d8 | air |  |
| 9 | 178.802 | 3 | 1.785 / 25.7 |  |
| 10 | 47.276 | 15.723 | 1.883 / 40.8 |  |
| 11 | -165.556 | 18.999 | air |  |
| 12 | infinity | 18.54 | air |  |
| 13 | 57.937 | 6.048 | 1.808 / 22.8 |  |
| 14 | 189.235 | d14 | air |  |
| 15 | 46.285 | 7.32 | 1.529 / 77.0 |  |
| 16 | 515.527 | 0.952 | air |  |
| 17 | 159.948 | 3.93 | 1.720 / 34.7 |  |
| 18 | 23.601 | 9.783 | 1.439 / 95.0 |  |
| 19 | -216.783 | d19 | air |  |
| 20 | infinity | 5.33 | air | stop |
| 21 | -25.724 | 3 | 1.620 / 36.3 | asphere |
| 22 | -723.014 | 1.633 | air |  |
| 23 | -400.657 | 3.075 | 1.883 / 40.8 |  |
| 24 | -128.898 | 2.347 | air | asphere |
| 25 | 96.634 | 11.009 | 1.595 / 67.7 |  |
| 26 | -32.065 | 0.25 | air |  |
| 27 | -89.04 | 3 | 1.883 / 40.8 |  |
| 28 | 127.582 | 10.849 | 1.439 / 95.0 |  |
| 29 | -37.474 | 0.343 | air |  |
| 30 | infinity | 2.3 | 1.517 / 64.2 | cover glass |
| 31 | infinity | 37.993 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.928006E-06 | -1.1935E-09 | 8.731906E-13 | -3.799588E-16 | 1.016989E-19 |
| 3 | 0 | -1.665279E-06 | 6.907559E-10 | -3.840067E-13 | -9.568675E-17 | 0 |
| 21 | 0 | 3.430806E-05 | -5.532435E-08 | 4.894009E-11 | -2.128652E-15 | 0 |
| 24 | 0 | 2.465537E-05 | -1.955541E-08 | -4.319787E-12 | 1.263193E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.993 | mm | 0.1 | printed | table 6A in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.993 | mm | 0.1 | printed | table 6A in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.993 | mm | 0.1 | printed | table 6A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths are calculated; the text says "about 25 mm".
- The half field is calculated from the largest image height of 21.6 mm in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.

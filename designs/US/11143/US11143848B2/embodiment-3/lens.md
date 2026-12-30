# Wide-angle lens for full-frame cine cameras, 14 elements, 35 mm, f/1.7

- lens: US11143848B2/embodiment-3
- source: US11143848B2
- example: Embodiment 3, tables 20A and 20B in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 34.98
- f_number: 1.7
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A fixed focal length lens from a patent of Austrian Capital Management GmbH for film cameras with a
full-frame sensor. The text gives a focal length of about 35 mm and the F-number 1.7. Two or three
spaces change for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d7 | d13 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 34.98 | 1.7 | 31.7 | infinity | 4.525 | 8.909 | 3.96 |
| 2 | 33.88 | not given | not given | 572.659 | 6.279 | 5.097 | 6.019 |
| 3 | 33.29 | not given | not given | 319.083 | 7.338 | 2.181 | 7.876 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.897 | 5.166 | 1.497 / 81.6 | asphere |
| 2 | 45.953 | 5.031 | air |  |
| 3 | 40.509 | 8.973 | 1.804 / 39.6 | asphere |
| 4 | 28.056 | 25.58 | air |  |
| 5 | -39.464 | 7.449 | 1.558 / 54.0 |  |
| 6 | 58.346 | 7.166 | 1.816 / 46.6 |  |
| 7 | -4208.834 | d7 | air |  |
| 8 | -98.648 | 5.898 | 1.855 / 24.8 |  |
| 9 | 71.21 | 13.988 | 1.883 / 40.8 |  |
| 10 | -69.363 | 0.25 | air |  |
| 11 | infinity | 14.641 | air |  |
| 12 | 81.33 | 8.866 | 1.808 / 22.8 |  |
| 13 | -9696.883 | d13 | air |  |
| 14 | 57.031 | 7.644 | 1.538 / 74.7 |  |
| 15 | 162.892 | 1.278 | air |  |
| 16 | 89.664 | 4 | 1.720 / 34.7 |  |
| 17 | 29.768 | 14.891 | 1.497 / 81.6 |  |
| 18 | 83.576 | d18 | air |  |
| 19 | infinity | 5.84 | air | stop |
| 20 | -40.464 | 3 | 1.883 / 40.8 |  |
| 21 | -101.968 | 0.25 | air | asphere |
| 22 | 69.59 | 9.613 | 1.595 / 67.7 |  |
| 23 | -45.417 | 0.25 | air |  |
| 24 | 368.632 | 3 | 1.883 / 40.8 |  |
| 25 | 36.199 | 10.833 | 1.439 / 95.0 |  |
| 26 | -46.824 | 1.008 | air |  |
| 27 | infinity | 2.3 | 1.517 / 64.2 | cover glass |
| 28 | infinity | 46.609 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 34.437 | 5.059106E-06 | -3.942643E-09 | 3.258342E-12 | -1.597597E-15 | 4.421237E-19 |
| 3 | 0 | -3.761787E-06 | 7.471088E-10 | -4.4967E-13 | -1.508576E-15 | 0 |
| 21 | 0 | 4.21433E-06 | 1.314932E-09 | 6.662541E-13 | -1.036041E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.609 | mm | 0.1 | printed | table 20A in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.609 | mm | 0.1 | printed | table 20A in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.609 | mm | 0.1 | printed | table 20A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths are calculated; the text says "about 35 mm".
- The half field is calculated from the largest image height of 21.6 mm in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.

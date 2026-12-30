# Standard lens for full-frame cine cameras, 13 elements, 49.2 mm, f/1.7

- lens: US11143848B2/embodiment-4
- source: US11143848B2
- example: Embodiment 4, tables 27A and 27B in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 49.2
- f_number: 1.7
- half_field_deg: 23.7
- wavelength_um: 0.5876
- reading: AI

## Description

A fixed focal length lens from a patent of Austrian Capital Management GmbH for film cameras with a
full-frame sensor. The text gives a focal length of about 50 mm and the F-number 1.7. Two or three
spaces change for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d10 | d12 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 49.2 | 1.7 | 23.7 | infinity | 16.593 | 6.804 | 0.25 |
| 2 | 48.02 | not given | not given | 1002 | 17.08 | 5.085 | 1.482 |
| 3 | 45.03 | not given | not given | 242 | 18.865 | 0.25 | 4.532 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.273 | 8.165 | 1.497 / 81.6 |  |
| 2 | 31.962 | 16.771 | air |  |
| 3 | -112.603 | 3.614 | 1.552 / 63.5 | asphere |
| 4 | 63.407 | 5.13 | air |  |
| 5 | 190.386 | 17.439 | 1.883 / 40.8 |  |
| 6 | -30.591 | 3.474 | 1.738 / 32.3 |  |
| 7 | 1056.449 | 7.57 | air |  |
| 8 | infinity | 9.995 | 1.893 / 20.4 | cover glass |
| 9 | -265.206 | 0.25 | air |  |
| 10 | infinity | d10 | air |  |
| 11 | 902.828 | 10.561 | 1.529 / 77.0 |  |
| 12 | -56.489 | d12 | air |  |
| 13 | -87.822 | 3 | 1.558 / 54.0 |  |
| 14 | -381.144 | 0.941 | air |  |
| 15 | 62.485 | 17.908 | 1.497 / 81.6 |  |
| 16 | -37.662 | 3 | 1.558 / 54.0 |  |
| 17 | -65.962 | -0.345 | air |  |
| 18 | infinity | 5.836 | air | stop |
| 19 | -153.13 | 8.436 | 1.638 / 42.4 | asphere |
| 20 | 50.99 | 8.541 | air |  |
| 21 | 89.336 | 10.839 | 1.595 / 67.7 |  |
| 22 | -40.17 | d22 | air |  |
| 23 | 121.756 | 3 | 1.638 / 42.4 |  |
| 24 | 32.784 | 4.722 | 1.497 / 81.6 |  |
| 25 | 39.036 | 8.508 | air |  |
| 26 | -76.501 | 3.996 | 1.883 / 40.8 | asphere |
| 27 | -64.47 | 0.25 | air |  |
| 28 | infinity | 2.3 | 1.517 / 64.2 | cover glass |
| 29 | infinity | 37.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.407725E-06 | -5.810684E-10 | -6.267993E-13 | -6.321127E-16 |
| 19 | 0 | -6.499083E-06 | -1.53575E-09 | 2.980041E-13 | 1.058766E-16 |
| 26 | 0 | -8.597449E-07 | 9.864617E-10 | -2.405687E-12 | 1.544049E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.5 | mm | 0.1 | printed | table 27A in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.5 | mm | 0.1 | printed | table 27A in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.5 | mm | 0.1 | printed | table 27A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths are calculated; the text says "about 50 mm".
- The half field is calculated from the largest image height of 21.6 mm in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.

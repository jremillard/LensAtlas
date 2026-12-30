# Camera lens with inner focusing, 17.36 mm, f/1.72

- lens: US8654448B2/example-3
- source: US8654448B2
- example: Example 3, in text.md
- type: camera lens, prime
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.36 to None
- f_number: 1.72 to None
- half_field_deg: 34.295 to None
- wavelength_um: 0.5876
- reading: AI

## Description

A wide camera lens by Olympus. To focus, only the middle group behind the stop moves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | infinity | 17.36 | 1.72 | 34.295 | 6.67 | 1.9 |
| 2 | 512.46 | not given | not given | not given | 6.12 | 2.45 |
| 3 | 146.44 | not given | not given | not given | 4.87 | 3.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -400 | 1 | 1.51633 / 64.14 | element 1, asphere |
| 2 | 11.737 | 4.15 | air | asphere |
| 3 | -21.991 | 0.71 | 1.49700 / 81.54 | element 2 |
| 4 | -65.112 | 0.11 | air |  |
| 5 | 28.013 | 3 | 1.83481 / 42.71 | element 3 |
| 6 | -44.074 | 0.31 | air |  |
| 7 | -86.746 | 3.51 | 1.83481 / 42.71 | element 4 |
| 8 | -12.794 | 0.7 | 1.80518 / 25.42 | element 5 |
| 9 | -24.813 | 2.88 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -9.812 | 0.7 | 1.69895 / 30.13 | element 6 |
| 12 | 53.04 | 0.1 | air |  |
| 13 | 38.469 | 4.3 | 1.78800 / 47.37 | element 7 |
| 14 | -14.305 | 0.1 | air |  |
| 15 | 400 | 2.72 | 1.74320 / 49.29 | element 8, asphere |
| 16 | -21.83 | d16 | air | asphere |
| 17 | -34.792 | 0.7 | 1.64769 / 33.79 | element 9 |
| 18 | 19.198 | 0.66 | air |  |
| 19 | 29.321 | 3.85 | 1.80610 / 40.92 | element 10, asphere |
| 20 | -43.934 | 10.66 | air | asphere |
| 21 | infinity | 4.08 | 1.51633 / 64.14 | filter |
| 22 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 100 | -5.67198E-05 | -2.01281E-07 | -9.07722E-10 | 9.74273E-12 | 0 |
| 2 | -0.734 | 3.29416E-05 | 4.79925E-07 | -1.33692E-08 | 9.60266E-11 | 0 |
| 15 | 0 | -3.78249E-05 | 5.74494E-07 | 7.15211E-10 | 1.56983E-11 | -1.24749E-13 |
| 16 | 0 | 2.77037E-05 | 3.58314E-07 | 1.01277E-08 | -1.34098E-10 | 9.70146E-13 |
| 19 | 0 | 3.53596E-05 | 5.39334E-07 | -4.17195E-09 | -3.77804E-12 | 0 |
| 20 | 0 | 2.86889E-05 | 2.29666E-07 | 1.70266E-09 | -3.20544E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.36 | mm | 0.0694 | printed | Example 3 |
| bf_1 | paraxial image distance from the last surface | position 1 | 0.75 | mm | 0.003 | printed | the last thickness of the table |
| bf_3 | paraxial image distance from the last surface | position 3 | 0.75 | mm | 0.0081 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is printed as "Magnification is -1/10", without an object distance. The object distance
  is calculated so that the image stays in its place. The magnification is then about -1/30, so the
  printed value seems to be a misprint.
- Position 3 is printed as 200 mm from object to image. The object distance is 200 mm minus the
  length of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

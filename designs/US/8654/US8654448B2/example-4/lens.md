# Camera lens with inner focusing, 17.34 mm, f/1.72

- lens: US8654448B2/example-4
- source: US8654448B2
- example: Example 4, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.34 to None
- f_number: 1.72 to None
- half_field_deg: 34.01 to None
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d9 | d14 |
|---|---|---|---|---|---|---|
| 1 | infinity | 17.34 | 1.72 | 34.01 | 5.85 | 1.75 |
| 2 | 508.29 | not given | not given | not given | 5.38 | 2.22 |
| 3 | 146.43 | not given | not given | not given | 4.31 | 3.29 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.085 | 1.4 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 11.349 | 3 | air | asphere |
| 3 | 27.663 | 2.67 | 1.91082 / 35.25 | element 2 |
| 4 | 331.721 | 2.16 | air |  |
| 5 | -17.561 | 1.2 | 1.65834 / 31.86 | element 3 |
| 6 | 29.67 | 0.15 | air |  |
| 7 | 19.863 | 3.61 | 1.88300 / 40.76 | element 4 |
| 8 | -27.507 | 2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -9.313 | 0.8 | 1.64726 / 32.67 | element 5 |
| 11 | 16.517 | 4.62 | 1.88300 / 40.76 | element 6 |
| 12 | -15.343 | 0.15 | air |  |
| 13 | -102.77 | 2.66 | 1.80610 / 40.92 | element 7, asphere |
| 14 | -18.452 | d14 | air | asphere |
| 15 | -21.498 | 1.2 | 1.80927 / 25.07 | element 8 |
| 16 | 42.091 | 0.15 | air |  |
| 17 | 35.847 | 4.62 | 1.80610 / 40.92 | element 9, asphere |
| 18 | -29.118 | 10.75 | air | asphere |
| 19 | infinity | 4.08 | 1.51633 / 64.14 | filter |
| 20 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.80856E-05 | 3.8783E-07 | 0 |
| 2 | 0.385 | -8.54254E-05 | -9.23948E-08 | 0 |
| 13 | 0 | -9.40289E-05 | -2.31647E-07 | -1.07583E-08 |
| 14 | 0 | 1.22124E-05 | -2.821E-07 | -4.15598E-09 |
| 17 | 0 | 2.2505E-05 | -7.85701E-08 | 0 |
| 18 | 0 | 4.35638E-07 | 5.5519E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.34 | mm | 0.0694 | printed | Example 4 |
| bf_1 | paraxial image distance from the last surface | position 1 | 0.75 | mm | 0.003 | printed | the last thickness of the table |
| bf_3 | paraxial image distance from the last surface | position 3 | 0.75 | mm | 0.003 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is printed as "Magnification is -1/10", without an object distance. The object distance
  is calculated so that the image stays in its place. The magnification is then about -1/30, so the
  printed value seems to be a misprint.
- Position 3 is printed as 200 mm from object to image. The object distance is 200 mm minus the
  length of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

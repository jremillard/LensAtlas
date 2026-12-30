# Camera lens with inner focusing, 17.34 mm, f/1.72

- lens: US8654448B2/example-2
- source: US8654448B2
- example: Example 2, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.34 to None
- f_number: 1.72 to None
- half_field_deg: 34.305 to None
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|---|
| 1 | infinity | 17.34 | 1.72 | 34.305 | 6.66 | 1.9 |
| 2 | 522.96 | not given | not given | not given | 6.1 | 2.45 |
| 3 | 146.44 | not given | not given | not given | 4.87 | 3.69 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -400 | 1 | 1.51633 / 64.14 | element 1, asphere |
| 2 | 12.678 | 3.55 | air | asphere |
| 3 | -49.555 | 0.8 | 1.49700 / 81.54 | element 2 |
| 4 | 82.373 | 0.84 | air |  |
| 5 | 26.827 | 5.89 | 1.83481 / 42.71 | element 3 |
| 6 | -11.929 | 0.8 | 1.80518 / 25.42 | element 4 |
| 7 | -21.066 | 3.38 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -9.968 | 0.7 | 1.69895 / 30.13 | element 5 |
| 10 | 49.045 | 0.1 | air |  |
| 11 | 36.72 | 4.2 | 1.75700 / 47.82 | element 6 |
| 12 | -14.75 | 0.1 | air |  |
| 13 | 400 | 3.16 | 1.74320 / 49.29 | element 7, asphere |
| 14 | -19.373 | d14 | air | asphere |
| 15 | -36.779 | 0.7 | 1.64769 / 33.79 | element 8 |
| 16 | 18.101 | 0.65 | air |  |
| 17 | 25.925 | 4.01 | 1.80610 / 40.92 | element 9, asphere |
| 18 | -51.427 | 10.3 | air | asphere |
| 19 | infinity | 4.08 | 1.51633 / 64.14 | filter |
| 20 | infinity | 0.74 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 100 | -5.34986E-05 | -4.79413E-07 | 2.00277E-09 | -5.77532E-13 | 0 |
| 2 | -0.673 | 5.59739E-05 | 5.36913E-09 | -5.0633E-09 | 6.52119E-11 | 0 |
| 13 | 0 | -2.10905E-05 | 1.03605E-06 | -1.80777E-08 | 2.5501E-10 | -1.16748E-12 |
| 14 | 0 | 5.20635E-05 | 4.68554E-07 | -3.37362E-09 | 6.50534E-11 | 0 |
| 17 | 0 | 4.98109E-05 | -4.84066E-07 | 9.43359E-09 | -5.83544E-11 | 0 |
| 18 | 0 | 3.73054E-05 | -5.60559E-07 | 1.14495E-08 | -6.30363E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.34 | mm | 0.0694 | printed | Example 2 |
| bf_1 | paraxial image distance from the last surface | position 1 | 0.74 | mm | 0.0095 | printed | the last thickness of the table |
| bf_3 | paraxial image distance from the last surface | position 3 | 0.74 | mm | 0.0094 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is printed as "Magnification is -1/10", without an object distance. The object distance
  is calculated so that the image stays in its place. The magnification is then about -1/30, so the
  printed value seems to be a misprint.
- Position 3 is printed as 200 mm from object to image. The object distance is 200 mm minus the
  length of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

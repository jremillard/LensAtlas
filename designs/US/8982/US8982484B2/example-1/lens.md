# Very fast camera lens, 10.92 mm, f/1.0

- lens: US8982484B2/example-1
- source: US8982484B2
- example: Example 1, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 10.92 to None
- f_number: 1 to None
- half_field_deg: 23.24 to None
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus with the very large opening f/1.0. The whole group behind the stop moves to
focus.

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

| position | object distance | focal length | F-number | half field (deg) | d8 | d17 |
|---|---|---|---|---|---|---|
| 1 | infinity | 10.92 | 1 | 23.24 | 3.44 | 3.54 |
| 2 | 882.49 | not given | not given | not given | 3.29 | 3.69 |
| 3 | 467 | not given | not given | not given | 3.15 | 3.83 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 201.143 | 2.08 | 1.77250 / 49.60 | element 1, asphere |
| 2 | -42.609 | 0.1 | air | asphere |
| 3 | 8.969 | 1.77 | 1.83481 / 42.73 | element 2 |
| 4 | 6.436 | 4.25 | air |  |
| 5 | -13.214 | 0.8 | 1.59551 / 39.24 | element 3 |
| 6 | 9 | 3.99 | 1.83481 / 42.73 | element 4 |
| 7 | -14.935 | 0.4 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -8 | 0.5 | 1.74077 / 27.79 | element 5 |
| 10 | 14.356 | 4 | 1.77377 / 47.17 | element 6 |
| 11 | -9.703 | 0.1 | air | asphere |
| 12 | 12.42 | 3 | 1.88300 / 40.76 | element 7 |
| 13 | -56.605 | 0.61 | air |  |
| 14 | 66.859 | 1.6 | 1.77377 / 47.17 | element 8, asphere |
| 15 | -40.043 | 0.1 | air | asphere |
| 16 | 17.768 | 0.8 | 1.75211 / 25.05 | element 9 |
| 17 | 6 | d17 | air |  |
| 18 | infinity | 0.3 | 1.51633 / 64.14 | filter |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 | filter |
| 21 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.23767E-04 | -6.2402E-07 | 1.52562E-08 | 0 |
| 2 | 0 | -8.62813E-05 | -1.54319E-07 | 1.34452E-08 | 0 |
| 11 | 0 | 3.29284E-04 | -4.77699E-06 | 5.5884E-08 | 0 |
| 14 | 0 | 5.34065E-04 | -2.45866E-05 | 2.32076E-07 | 0 |
| 15 | 0 | 6.34365E-04 | -2.10055E-05 | 2.0752E-07 | 3.38694E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.92 | mm | 0.0437 | printed | Example 1 |
| bf_1 | paraxial image distance from the last surface | position 1 | 0.62 | mm | 0.0086 | printed | the last thickness of the table |
| bf_3 | paraxial image distance from the last surface | position 3 | 0.62 | mm | 0.0042 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is printed as a magnification of 1/85, without an object distance. The object distance
  is calculated so that the image stays in its place.
- Position 3 is printed as 500 mm from object to image. The object distance is this minus the length
  of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

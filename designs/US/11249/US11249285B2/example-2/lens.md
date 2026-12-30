# Camera lens, 5 elements

- lens: US11249285B2/example-2
- source: US11249285B2
- example: Example 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KYOCERA Corporation from the patent "Imaging lens with five lenses of --+-+
refractive powers". It has 5 elements and 4 aspheric surfaces. The patent prints no focal length; the table gives 5.304 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.303 | 1.2 | 1.51633 / 64.1 | element 1 |
| 2 | 3.676 | 3.68 | air |  |
| 3 | -4.559 | 3 | 1.816 / 46.6 | element 2 |
| 4 | -6.494 | 1.31 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 7.32 | 2.65 | 1.51823 / 58.9 | element 3, asphere |
| 7 | -8.687 | 1.17 | air | asphere |
| 8 | 10.795 | 1.2 | 1.95906 / 17.5 | element 4 |
| 9 | 5.541 | 0.16 | air |  |
| 10 | 7.511 | 2.77 | 1.497 / 81.5 | element 5, asphere |
| 11 | -15.372 | 6.25 | air | asphere |
| 12 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.06867 | -3.40959E-04 | 2.39255E-06 | -2.03951E-06 | -5.59601E-08 |
| 7 | -3.66204 | 1.12755E-03 | -8.35946E-05 | 7.18843E-07 | -8.40703E-08 |
| 10 | 2.38236 | 3.10131E-03 | -1.8845E-04 | 4.20285E-06 | -2.32709E-07 |
| 11 | -18.4492 | 1.86449E-03 | 3.46051E-05 | 1.1883E-06 | -3.7539E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.11 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 5.304 mm follows from the table.

# Camera lens, 5 elements

- lens: US11249285B2/example-3
- source: US11249285B2
- example: Example 3, in text.md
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
refractive powers". It has 5 elements and 4 aspheric surfaces. The patent prints no focal length; the table gives 6.893 mm.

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
| 1 | 8.402 | 3.5 | 1.48749 / 70.2 | element 1 |
| 2 | 3.503 | 3.2 | air |  |
| 3 | -4.704 | 3.47 | 1.804 / 46.6 | element 2 |
| 4 | -8.424 | 0.1 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 17.081 | 2.2 | 1.603 / 65.4 | element 3, asphere |
| 7 | -18.466 | 0.1 | air | asphere |
| 8 | 10.273 | 2.62 | 1.95906 / 17.5 | element 4 |
| 9 | 5.74 | 0.1 | air |  |
| 10 | 5.203 | 3.3 | 1.51633 / 64.1 | element 5, asphere |
| 11 | -8.214 | 8.28 | air | asphere |
| 12 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1.4648 | -3.2358E-05 | -1.1609E-05 | -1.0817E-06 | -2.9267E-08 |
| 7 | 0 | -5.5985E-04 | 1.5982E-05 | -2.0882E-06 | 0 |
| 10 | -2.5229 | 6.3648E-04 | 1.7058E-05 | -1.8201E-06 | -5.8648E-08 |
| 11 | 1 | 5.4872E-04 | -2.7694E-05 | 3.9109E-06 | -3.03E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.14 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 6.893 mm follows from the table.

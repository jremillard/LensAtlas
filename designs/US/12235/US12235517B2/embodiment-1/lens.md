# Camera lens, 4 elements

- lens: US12235517B2/embodiment-1
- source: US12235517B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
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

A camera lens by YEJIA OPTICAL TECHNOLOGY (GUANGDONG) CORPORATION from the patent "Large-aperture
four-piece optical lens". It has 4 elements and 4 aspheric surfaces. The patent prints no focal length; the table gives 28.27 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.83 | 15.42 | 1.492 / 57.98 | element 1, asphere |
| 2 | -10.4 | 4.5 | air | asphere |
| 3 | 20.42 | 2.43 | 1.584 / 27.86 | element 2, asphere |
| 4 | 4.62 | 6.56 | air | asphere |
| 5 | 20.99 | 13.8 | 1.487 / 70.42 | element 3 |
| 6 | -30.17 | 0.09 | air |  |
| 7 | 17.96 | 11.24 | 1.755 / 52.3 | element 4 |
| 8 | 54.09 | 4.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.9E-05 | 9.32E-08 | -3.69E-10 | 6.38E-13 | -3.68E-16 |
| 2 | -4.932 | 1.1E-05 | -4.95E-08 | 6.47E-11 | 4E-16 | 0 |
| 3 | -0.884 | -1.07E-04 | 3.52E-07 | -6.71E-10 | 3.73E-13 | 0 |
| 4 | -1.77 | 5.28E-06 | 1.25E-07 | -6.4E-10 | 8.26E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 4.31 | mm | 0.57 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 28.27 mm follows from the table.

# Camera lens, 5 elements

- lens: US9239514B2/embodiment-3
- source: US9239514B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 20.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging apparatus and electronic device for
producing stereoscopic images". It has 5 elements and 8 aspheric surfaces. The patent prints no focal length; the table gives 10.57 mm, with a half field of 20.9 degrees.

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
- Half field: 20.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -161.3 | 0.6 | 1.53 / 55.8 | element 1 |
| 2 | 7.581 | 3.596 | air |  |
| 3 | -5.814 | 1.2 | 1.61 / 27 | element 2, asphere |
| 4 | -5.043 | 1 | air | asphere |
| 5 | infinity | 0.3 | 1.52 / 64.2 |  |
| 6 | infinity | 1.5 | air |  |
| 7 | 5.722 | 2.219 | 1.53 / 55.8 | element 3, asphere |
| 8 | -5.806 | 0.774 | air | asphere |
| 9 | -9.461 | 0.644 | 1.61 / 27 | element 4, asphere |
| 10 | 5.285 | 2.25 | air | asphere |
| 11 | -28.253 | 1.012 | 1.53 / 55.8 | element 5, asphere |
| 12 | -6.229 | 7 | air | asphere |
| 13 | infinity | 0.5 | 1.52 / 64.2 |  |
| 14 | infinity | 3.907 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0.895 | 0 | 1.06E-04 |
| 4 | 0.226 | 6.29E-04 | 8.85E-05 |
| 7 | -0.79 | -1.63E-04 | 2.62E-05 |
| 8 | -1 | 1.89E-03 | -2.22E-05 |
| 9 | -1 | 2.39E-03 | -7.58E-05 |
| 10 | 0.591 | -4.93E-04 | -4.01E-05 |
| 11 | 1 | -1.31E-04 | 8.32E-06 |
| 12 | -0.718 | -2.17E-05 | 4.45E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 3.907 | mm | 0.21 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 10.57 mm follows from the table.

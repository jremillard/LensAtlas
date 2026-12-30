# Camera lens, 7 elements

- lens: US10976523B2/embodiment-2
- source: US10976523B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 39.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens assembly". It
has 7 elements with spherical surfaces only. The patent prints no focal length; the table gives 4 mm, with a half field of 39.15
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 behind surface 4, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 39.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.846 | 0.6747 | 1.55 / 56.1 | element 1, conic |
| 2 | 5.2455 | 0.1 | air | conic |
| 3 | 10.6222 | 0.2 | 1.67 / 20.4 | element 2, conic |
| 4 | 3.632 | 0.2 | air | conic |
| 5 | 2.1915 | 0.4367 | 1.55 / 56.1 | element 3, conic |
| 6 | 8.5384 | 0.4486 | air | conic |
| 7 | -4.9798 | 0.2 | 1.65 / 23.5 | element 4, conic |
| 8 | -8.6768 | 0.1668 | air | conic |
| 9 | 8.0741 | 0.6323 | 1.55 / 56.1 | element 5, conic |
| 10 | 7.908 | 0.1741 | air | conic |
| 11 | 5.7297 | 0.6412 | 1.65 / 23.5 | element 6, conic |
| 12 | -3.8977 | 0.1825 | air | conic |
| 13 | -2.6256 | 0.2115 | 1.54 / 55.7 | element 7, conic |
| 14 | 3.0993 | 0.73 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 0.0644 |
| 2 | 4.9317 |
| 3 | -86.0357 |
| 4 | 0.1 |
| 5 | -1.3248 |
| 6 | 7.7166 |
| 7 | 10.5221 |
| 8 | 38.3944 |
| 9 | 12.8192 |
| 10 | -52.4245 |
| 11 | -45.304 |
| 12 | -7.064 |
| 13 | -0.0452 |
| 14 | -15.7887 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.73 | mm | 0.08 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4 mm follows from the table.

# Camera lens, 9 elements, 31.9 mm, f/1.86

- lens: US6603610B2/embodiment-2
- source: US6603610B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.9
- f_number: 1.86
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Corporation from the patent "Wide-angle lens system". It has 9 elements and
one aspheric surface. The focal length is 31.9 mm at f/1.86, with a half field of 34.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.7 | 4.68 | 1.72916 / 54.7 | element 1 |
| 2 | -5402.519 | 0.53 | air |  |
| 3 | 195.22 | 1.67 | 1.76182 / 26.5 | element 2 |
| 4 | 33.385 | 3.13 | air |  |
| 5 | 93 | 1.3 | 1.618 / 63.4 | element 3 |
| 6 | 23.44 | 12.29 | air |  |
| 7 | 38.68 | 5 | 1.801 / 35 | element 4 |
| 8 | -126.23 | 4.96 | air |  |
| 9 | -44.1 | 1.9 | 1.51742 / 52.4 | element 5 |
| 10 | 18 | 9.39 | 1.804 / 46.6 | element 6 |
| 11 | -76.639 | 1.2 | air |  |
| 12 | infinity | 7.08 | air | stop in the patent, stop |
| 13 | -20.325 | 1.6 | 1.84666 / 23.8 | 12 in the patent, element 7 |
| 14 | 36.65 | 4.74 | 1.7275 / 40.3 | 13 in the patent, element 8 |
| 15 | -48.377 | 0.1 | air | 14 in the patent, asphere |
| 16 | 1644.629 | 4.42 | 1.7725 / 49.6 | 15 in the patent, element 9 |
| 17 | -25.2 | 36.87 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | 2.012E-05 | 2.416E-08 | 9.119E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.9 | mm | 0.128 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.87 | mm | 0.147 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 16 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.

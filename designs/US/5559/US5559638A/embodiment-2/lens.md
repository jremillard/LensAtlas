# Camera lens, 11 elements, 28.25 mm, f/2.03

- lens: US5559638A/embodiment-2
- source: US5559638A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.25
- f_number: 2.03
- half_field_deg: 38.03
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system #6". It has 11
elements and one aspheric surface. The focal length is 28.25 mm at f/2.03, with a half field of
38.03 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.03 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.1556 | 2.2309 | 1.83481 / 42.72 | element 1 |
| 2 | 23.4988 | 7.4707 | air |  |
| 3 | 73.9423 | 4.1424 | 1.80518 / 25.43 | element 2 |
| 4 | -282.7096 | 2.287 | air |  |
| 5 | 80.3451 | 1.7526 | 1.51633 / 64.15 | element 3 |
| 6 | 22.0225 | 7.4954 | air |  |
| 7 | -56.6543 | 1.7515 | 1.58144 / 40.75 | element 4 |
| 8 | 63.1483 | 0.15 | air |  |
| 9 | 31.8467 | 7.2789 | 1.816 / 46.62 | element 5 |
| 10 | -29.3807 | 1.7445 | 1.7552 / 27.51 | element 6 |
| 11 | -55.6671 | 1.78 | air |  |
| 12 | 25.0105 | 2.7481 | 1.7725 / 49.66 | element 7 |
| 13 | 32.1678 | 6.2729 | air |  |
| 14 | infinity | 5.6354 | air | stop |
| 15 | -16.2897 | 1.7981 | 1.80518 / 25.43 | element 8 |
| 16 | -21.9192 | 0.8484 | air |  |
| 17 | -33.1947 | 1.7817 | 1.80518 / 25.43 | element 9 |
| 18 | 327.1839 | 2.9319 | 1.6779 / 55.33 | element 10 |
| 19 | -48.0718 | 0.15 | air | asphere |
| 20 | -693.9452 | 5.7211 | 1.741 / 52.68 | element 11 |
| 21 | -22.5323 | 37.025569 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | 2.2416E-05 | 2.5421E-08 | -5.2061E-11 | -6.6652E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.25 | mm | 0.113 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.

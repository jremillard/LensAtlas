# Camera lens, 4 elements, 4.62 mm, f/2.8

- lens: US7248421B2/lens-table-2
- source: US7248421B2
- example: Lens table 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.62
- f_number: 2.8
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Image forming optical system and electronic
instrument using the same". It has 4 elements and 4 aspheric surfaces. The focal length is 4.62 mm
at f/2.8, with a half field of 33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.85 | 0.89 | 1.5163 / 64.1 | element 1 |
| 3 | -20.08 | 0.67 | air |  |
| 4 | -2.42 | 0.5 | 1.5839 / 30.2 | element 2, asphere |
| 5 | 23.95 | 1.57 | 1.5091 / 56.2 | element 3 |
| 6 | -1.24 | 0.05 | air | asphere |
| 7 | 1.66 | 0.49 | 1.5839 / 30.2 | element 4, asphere |
| 8 | 0.89 | 1.33 | air | asphere |
| 9 | infinity | 1 | 1.5163 / 64.1 |  |
| 10 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -8.666 | -5.9446E-02 | 2.3227E-02 | -4.513E-03 | 7.0562E-04 |
| 6 | -4.2776 | -5.201E-02 | 1.8759E-02 | -3.3248E-03 | 4.0585E-04 |
| 7 | -5.67 | -9.5173E-03 | 0 | 0 | 0 |
| 8 | -3.7822 | -1.2552E-02 | 2.3741E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.62 | mm | 0.039 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 4.601 mm and the patent prints 4.62. The cause is not known; real
  rays focus sharply at the printed image plane. The tolerance of the expected value is wide enough
  for this.

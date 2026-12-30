# Fisheye lens, 8 elements, 0.8 mm, f/2

- lens: US12375816B2/example-3
- source: US12375816B2
- example: Example 3, in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.8
- f_number: 2
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by Canon from a patent on image pickup systems. It has 8 elements and 6 aspheric
surfaces. The focal length is 0.8 mm at f/2, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.24 | 1.2 | 1.883 / 40.8 | element 1 |
| 2 | 9 | 5.16 | air |  |
| 3 | 45.7 | 1 | 1.883 / 40.8 | element 2, asphere |
| 4 | 7.03 | 3.06 | air | asphere |
| 5 | 18.85 | 0.5 | 1.774 / 49.5 | element 3 |
| 6 | 2.86 | 1.59 | air |  |
| 7 | -7.87 | 0.48 | 1.851 / 40.1 | element 4, asphere |
| 8 | 127.24 | 2.12 | air | asphere |
| 9 | infinity | 0.85 | air |  |
| 10 | 13.04 | 0.66 | 1.871 / 21.8 | element 5 |
| 11 | -7.2 | 2.67 | air |  |
| 12 | 7.65 | 1.38 | 1.698 / 52.4 | element 6 |
| 13 | -2.4 | 0.48 | 1.922 / 20.8 | element 7 |
| 14 | 9.84 | 0.1 | air |  |
| 15 | 4.78 | 1.86 | 1.583 / 59.4 | element 8, asphere |
| 16 | -2.92 | 1.21 | air | asphere |
| 17 | infinity | 0.95 | 1.560 / 56.0 | filter |
| 18 | infinity | 1.64 | air |  |
| 19 | infinity | 0.3 | 1.500 / 63.0 | filter |
| 20 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.227E-03 | -2.336E-05 | 3.436E-07 | -1.388E-09 | 0 | 0 | 0 |
| 4 | 0 | -3.097E-04 | 1.607E-05 | -6.544E-07 | 1.03E-09 | 0 | 0 | 0 |
| 7 | 0 | -1.228E-02 | 5.124E-04 | -2.807E-05 | 4.846E-05 | 7.157E-07 | 0 | 0 |
| 8 | 0 | -4.179E-03 | 3.391E-04 | 7.445E-05 | 7.554E-05 | 1.622E-06 | 0 | 0 |
| 15 | -2e-1 | -5.342E-03 | 1.716E-04 | -3.133E-06 | 3.322E-08 | -2.118E-10 | 7.829E-13 | -1.317E-15 |
| 16 | -2.039 | -2.201E-03 | -1.905E-04 | -5.068E-06 | 2.725E-06 | -1.297E-07 | 2.092E-09 | -9.425E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8 | mm | 0.0052 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

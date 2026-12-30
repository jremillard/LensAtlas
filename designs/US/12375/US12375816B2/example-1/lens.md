# Fisheye lens, 8 elements, 1.42 mm, f/2.8

- lens: US12375816B2/example-1
- source: US12375816B2
- example: Example 1, in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.42
- f_number: 2.8
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by Canon from a patent on image pickup systems. It has 8 elements and 5 aspheric
surfaces. The focal length is 1.42 mm at f/2.8, with a half field of 90 degrees.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.48 | 1 | 1.868 / 41.7 | element 1 |
| 2 | 8 | 3.43 | air |  |
| 3 | 44.02 | 1 | 1.498 / 68.4 | element 2, asphere |
| 4 | 7.51 | 2.75 | air | asphere |
| 5 | 7.23 | 0.6 | 1.767 / 49.8 | element 3 |
| 6 | 2.15 | 2.06 | air |  |
| 7 | -9.32 | 2.24 | 1.851 / 40.1 | element 4, asphere |
| 8 | -4.6 | 0.81 | air |  |
| 9 | infinity | 0.82 | air |  |
| 10 | -16.21 | 0.71 | 1.742 / 25.7 | element 5 |
| 11 | -4.05 | 1.14 | air |  |
| 12 | 158.1 | 1.44 | 1.694 / 52.6 | element 6 |
| 13 | -2.26 | 0.24 | 1.922 / 20.8 | element 7 |
| 14 | 13.82 | 0.1 | air |  |
| 15 | 7.74 | 2.79 | 1.583 / 59.4 | element 8, asphere |
| 16 | -2.78 | 2.1 | air | asphere |
| 17 | infinity | 0.65 | 1.516 / 64.1 | filter |
| 18 | infinity | 1.111681 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.38E-03 | -2.469E-05 | 3.957E-07 | -2.087E-09 | 0 | 0 | 0 |
| 4 | 0 | -3.975E-04 | 1.727E-05 | -5.901E-07 | 2.886E-09 | 0 | 0 | 0 |
| 7 | 0 | -5.784E-03 | 5.098E-04 | -1.431E-04 | 1.201E-05 | 2.842E-07 | 0 | 0 |
| 15 | -2e-1 | -4.898E-03 | 3.008E-04 | -8.43E-06 | 1.288E-07 | -1.117E-09 | 5.174E-12 | -9.931E-15 |
| 16 | -1.566 | -1.758E-03 | -2.258E-04 | -1.643E-06 | 5.691E-08 | 5.709E-08 | -2.467E-09 | 2.799E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.42 | mm | 0.0077 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

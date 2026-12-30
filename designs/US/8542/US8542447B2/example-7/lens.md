# Telephoto lens with a diffractive surface, 390.1 mm, f/2.9

- lens: US8542447B2/example-7
- source: US8542447B2
- example: Numerical Example 7, in text.md
- type: camera lens, telephoto
- elements: 15
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390.1
- f_number: 2.9
- half_field_deg: 3.17
- wavelength_um: 0.5876
- reading: AI

## Description

A long camera lens by Canon. A diffractive surface between two elements takes away part of the color
error, so the lens can be short and light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.753 | 23.93 | 1.52249 / 59.8 | element 1, asphere |
| 2 | -4986.263 | 5.5 | 1.92286 / 18.9 | diffractive, element 2 |
| 3 | infinity | 80 | air |  |
| 4 | 116.97 | 11.85 | 1.51742 / 52.4 | element 3, asphere |
| 5 | -426.615 | 1.7 | 1.55324 / 39.8 | element 4 |
| 6 | -225.276 | 3 | 1.74077 / 27.8 | element 5 |
| 7 | 305.842 | 22.7 | air |  |
| 8 | 1475.657 | 3.6 | 1.80809 / 22.8 | element 6 |
| 9 | -319.286 | 3.2 | 1.88300 / 40.8 | element 7 |
| 10 | 104.1 | 80.28 | air | asphere |
| 11 | infinity | 5.67 | air | stop |
| 12 | 133.801 | 2.18 | 1.84666 / 23.8 | element 8 |
| 13 | 59.035 | 8.63 | 1.65160 / 58.5 | element 9 |
| 14 | -129.184 | 11.59 | air |  |
| 15 | 120.042 | 5.12 | 1.84666 / 23.8 | element 10 |
| 16 | -99.623 | 1.9 | 1.72 / 50.2 | element 11 |
| 17 | 37.62 | 4.28 | air |  |
| 18 | -249.579 | 1.67 | 1.88300 / 40.8 | element 12 |
| 19 | 87.083 | 2.7 | air |  |
| 20 | 71.942 | 5.5 | 1.75520 / 27.5 | element 13 |
| 21 | -913.646 | 4.85 | air |  |
| 22 | 44.669 | 6.98 | 1.762 / 40.1 | element 14, asphere |
| 23 | 913.315 | 1.87 | 1.80809 / 22.8 | element 15 |
| 24 | 71.162 | 3 | air |  |
| 25 | infinity | 2.2 | 1.48749 / 70.2 | filter |
| 26 | infinity | 60.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.310997 | -1.88211E-08 | -1.63207E-12 | -8.69191E-17 | -4.64788E-21 | -2.75696E-24 | 2.40295E-28 |
| 4 | -0.721555 | -5.31484E-08 | -2.35702E-11 | -6.48716E-17 | 1.12513E-18 | 1.3867E-22 | -2.35317E-25 |
| 10 | -0.918761 | 1.66322E-07 | -4.12914E-12 | -2.47961E-14 | 9.74885E-17 | -5.30167E-20 | -4.77088E-24 |
| 22 | -0.374658 | -2.56192E-07 | 1.06635E-09 | -8.09059E-12 | 2.93722E-14 | -5.00137E-17 | 3.25128E-20 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 2 | -2.3522E-05 | 5.66764E-10 | -2.51468E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390.1 | mm | 1.56 | printed | lens table of Numerical Example 7 |
| bf | paraxial image distance from the last surface |  | 60.28 | mm | 1.4 | printed | Numerical Example 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance follows from the table within 1.1 mm only. The printed focal lengths of lens 2
  (surfaces 2 and 3) and of the resin layer (surfaces 5 and 6) do not quite follow either, so one of
  these numbers is not exact. The table is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

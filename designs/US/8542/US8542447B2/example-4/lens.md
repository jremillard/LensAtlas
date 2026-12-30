# Telephoto lens with a diffractive surface, 390.39 mm, f/2.9

- lens: US8542447B2/example-4
- source: US8542447B2
- example: Numerical Example 4, in text.md
- type: camera lens, telephoto
- elements: 14
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390.39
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
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.222 | 23.48 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 2501.77 | 85 | air |  |
| 3 | 141.911 | 10.33 | 1.52249 / 59.8 | element 2, asphere |
| 4 | -1255.204 | 2 | 1.7583 / 21.6 | element 3 |
| 5 | -439.172 | 3 | 1.80809 / 22.8 | diffractive, element 4 |
| 6 | 834.723 | 13.51 | air |  |
| 7 | 334.44 | 5.25 | 1.80809 / 22.8 | element 5 |
| 8 | -989.979 | 3.2 | 1.88300 / 40.8 | element 6 |
| 9 | 90.016 | 85.69 | air | asphere |
| 10 | infinity | 14.6 | air | stop |
| 11 | -6387.585 | 1.8 | 1.80809 / 22.8 | element 7 |
| 12 | 60.384 | 8.07 | 1.75700 / 47.8 | element 8 |
| 13 | -146.918 | 4.62 | air |  |
| 14 | 71.558 | 6.16 | 1.84666 / 23.9 | element 9 |
| 15 | -150.033 | 1.7 | 1.60562 / 43.7 | element 10 |
| 16 | 34.545 | 6.05 | air |  |
| 17 | -99.225 | 1.8 | 1.80400 / 46.6 | element 11 |
| 18 | 94.061 | 2.85 | air |  |
| 19 | 148.473 | 5.27 | 1.69895 / 30.1 | element 12, asphere |
| 20 | -212.785 | 0.2 | air |  |
| 21 | 51.465 | 3 | 1.84666 / 23.9 | element 13 |
| 22 | 38.256 | 8 | 1.62004 / 36.3 | element 14 |
| 23 | 321.333 | 15 | air |  |
| 24 | infinity | 2.2 | 1.51633 / 64.1 | filter |
| 25 | infinity | 54.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.443167 | 1.61268E-08 | 9.4231E-13 | -6.75801E-17 | 8.5841E-21 | 0 |
| 3 | -7.08791 | 1.84605E-07 | -6.59868E-11 | 1.54827E-14 | -3.87964E-18 | 3.38607E-22 |
| 9 | 1.34573 | -1.80792E-07 | -6.3644E-11 | 2.27896E-14 | -1.628E-17 | 0 |
| 19 | -4.32469 | 2.20868E-07 | 1.49483E-10 | -9.07192E-13 | 1.19746E-15 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 5 | -6.06867E-05 | 1.42322E-09 | -8.05073E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390.39 | mm | 1.56 | printed | lens table of Numerical Example 4 |
| bf | paraxial image distance from the last surface |  | 54.78 | mm | 0.219 | printed | Numerical Example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the thin resin layer behind surface 4 is not the printed one. The patent prints
  1.70877, the value of its table of resins. With it the focal length and the image distance do not
  follow, and the layer does not have the printed focal length of 803.96 mm. The index 1.7583
  follows from that focal length. With it the focal length and image distance of the whole lens
  follow too, and the light comes together sharply.
- The table was read by an AI from the text of the patent and traced before it was taken.

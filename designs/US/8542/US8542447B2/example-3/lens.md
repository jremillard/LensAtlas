# Telephoto lens with a diffractive surface, 195.47 mm, f/2.05

- lens: US8542447B2/example-3
- source: US8542447B2
- example: Numerical Example 3, in text.md
- type: camera lens, telephoto
- elements: 14
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195.47
- f_number: 2.05
- half_field_deg: 6.32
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
- Half field: 6.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.436 | 20.65 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 596.019 | 37 | air |  |
| 3 | 71.314 | 12 | 1.48749 / 70.2 | element 2, asphere |
| 4 | -495.173 | 1.5 | 1.837 / 17.6 | element 3 |
| 5 | -322.11 | 4 | 1.80809 / 22.8 | diffractive, element 4 |
| 6 | 264.782 | 3.1 | air |  |
| 7 | infinity | 4.5 | air | flare stop |
| 8 | 652.539 | 2.84 | 1.80809 / 22.8 | element 5 |
| 9 | -326.33 | 3 | 1.72916 / 54.7 | element 6 |
| 10 | 49.503 | 25.99 | air |  |
| 11 | infinity | 4.44 | air | stop |
| 12 | 83.885 | 2.1 | 1.80809 / 22.8 | element 7, asphere |
| 13 | 59.752 | 7.2 | 1.77250 / 49.6 | element 8 |
| 14 | 1544.962 | 2.89 | air |  |
| 15 | 261.072 | 1.75 | 1.69680 / 55.5 | element 9 |
| 16 | 58.113 | 4.73 | air |  |
| 17 | -79.915 | 4.92 | 1.84666 / 23.8 | element 10 |
| 18 | -41.626 | 1.8 | 1.54072 / 47.2 | element 11 |
| 19 | 84.513 | 3.12 | air |  |
| 20 | 101.663 | 6.54 | 1.78800 / 47.4 | element 12 |
| 21 | -57.108 | 2 | 1.80809 / 22.8 | element 13 |
| 22 | -272.172 | 0.2 | air |  |
| 23 | 77.436 | 4.74 | 1.80000 / 29.8 | element 14 |
| 24 | 229.569 | 3.4 | air |  |
| 25 | infinity | 2.2 | 1.51633 / 64.1 | filter |
| 26 | infinity | 59.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.274083 | -7.98932E-08 | -1.80103E-11 | -3.45214E-15 | -1.93575E-18 | 7.25251E-22 | -2.30955E-25 |
| 3 | 0.770173 | -8.19748E-07 | -2.86457E-10 | -6.31127E-14 | -7.04668E-17 | 4.05331E-20 | -1.03338E-23 |
| 12 | 1.48193 | -1.01444E-08 | -3.36115E-10 | 1.88115E-12 | -4.07555E-15 | 2.8262E-18 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 5 | -8.71428E-05 | 5.59826E-09 | -1.89705E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195.47 | mm | 0.782 | printed | lens table of Numerical Example 3 |
| bf | paraxial image distance from the last surface |  | 59.9 | mm | 0.24 | printed | Numerical Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the thin resin layer behind surface 4 is not the printed one. The patent prints
  1.78927, the value of its table of resins. With it the focal length and the image distance do not
  follow, and the layer does not have the printed focal length of 923.84 mm. The index 1.837 follows
  from that focal length. With it the focal length and image distance of the whole lens follow too,
  and the light comes together sharply.
- The table was read by an AI from the text of the patent and traced before it was taken.

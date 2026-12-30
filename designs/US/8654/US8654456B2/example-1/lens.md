# Telephoto lens with a diffractive surface, 195.2 mm, f/2.05

- lens: US8654456B2/example-1
- source: US8654456B2
- example: Numerical Example 1, in text.md
- type: camera lens, telephoto
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195.2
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
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.431 | 18.72 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 683.902 | 37 | air |  |
| 3 | 64.154 | 16.61 | 1.48749 / 70.2 | element 2, asphere |
| 4 | -113.235 | 4 | 1.67270 / 32.1 | diffractive, element 3 |
| 5 | 233.279 | 2.62 | air |  |
| 6 | infinity | 4.5 | air |  |
| 7 | -16393.125 | 2.82 | 1.80809 / 22.8 | element 4 |
| 8 | -212.349 | 3 | 1.72916 / 54.7 | element 5 |
| 9 | 53.963 | 24.45 | air |  |
| 10 | infinity | 4.44 | air | stop |
| 11 | 119.822 | 2.1 | 1.80809 / 22.8 | element 6, asphere |
| 12 | 53.559 | 7.44 | 1.77250 / 49.6 | element 7 |
| 13 | -300.676 | 2.89 | air |  |
| 14 | 165.882 | 1.75 | 1.69680 / 55.5 | element 8 |
| 15 | 53.769 | 6.07 | air |  |
| 16 | -76.729 | 4.85 | 1.84666 / 23.8 | element 9 |
| 17 | -42.047 | 1.8 | 1.54072 / 47.2 | element 10 |
| 18 | 84.845 | 3.12 | air |  |
| 19 | 166.424 | 4.8 | 1.72000 / 43.7 | element 11 |
| 20 | -86.299 | 2 | 1.80809 / 22.8 | element 12 |
| 21 | -254.89 | 0.2 | air |  |
| 22 | 68.94 | 5.48 | 1.88300 / 40.8 | element 13 |
| 23 | 411.403 | 3.4 | air |  |
| 24 | infinity | 2.2 | 1.51633 / 64.1 | filter |
| 25 | infinity | 61.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.311694 | -3.26533E-08 | -8.42938E-12 | -5.18825E-15 | 8.3251E-19 | -1.76017E-22 | -5.56453E-26 |
| 3 | -0.0700706 | -3.8666E-07 | -1.07198E-10 | -1.24876E-13 | 6.07652E-17 | -5.06077E-20 | 1.17419E-23 |
| 11 | 2.90675 | 6.77341E-08 | -4.58312E-10 | 2.46195E-12 | -5.03066E-15 | 3.4547E-18 | -5.56453E-26 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 4 | -1.051E-04 | 2.26461E-08 | -1.42519E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195.2 | mm | 0.781 | printed | lens table of Numerical Example 1 |
| bf | paraxial image distance from the last surface |  | 61.13 | mm | 0.245 | printed | Numerical Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

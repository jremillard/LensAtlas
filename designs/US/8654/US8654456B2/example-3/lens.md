# Telephoto lens with a diffractive surface, 390.43 mm, f/2.9

- lens: US8654456B2/example-3
- source: US8654456B2
- example: Numerical Example 3, in text.md
- type: camera lens, telephoto
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390.43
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.822 | 23.04 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 688.657 | 84.94 | air |  |
| 3 | 116.272 | 15.84 | 1.49700 / 81.5 | element 2, asphere |
| 4 | -167.612 | 3 | 1.85026 / 32.3 | diffractive, element 3 |
| 5 | -4103.131 | 13.51 | air |  |
| 6 | 317.822 | 5.23 | 1.80809 / 22.8 | element 4 |
| 7 | -1050.627 | 3.2 | 1.88300 / 40.8 | element 5 |
| 8 | 89.262 | 85.69 | air | asphere |
| 9 | infinity | 11.74 | air | stop |
| 10 | 986.786 | 1.8 | 1.80809 / 22.8 | element 6 |
| 11 | 50.138 | 8.59 | 1.75700 / 47.8 | element 7 |
| 12 | -166.862 | 4.62 | air |  |
| 13 | 89.328 | 6.24 | 1.84666 / 23.9 | element 8 |
| 14 | -92.356 | 1.7 | 1.60562 / 43.7 | element 9 |
| 15 | 41.271 | 6.61 | air |  |
| 16 | -94.722 | 1.8 | 1.80400 / 46.6 | element 10 |
| 17 | 71.483 | 2.85 | air |  |
| 18 | 75.721 | 6.78 | 1.73800 / 32.3 | element 11, asphere |
| 19 | -165.12 | 0.2 | air |  |
| 20 | 60.328 | 3 | 1.84666 / 23.9 | element 12 |
| 21 | 50.612 | 4.26 | 1.61340 / 44.3 | element 13 |
| 22 | 113.094 | 15 | air |  |
| 23 | infinity | 2.2 | 1.51633 / 64.1 | filter |
| 24 | infinity | 57.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.361917 | 2.45793E-08 | 1.77214E-12 | -9.6353E-18 | 1.40035E-20 | 0 |
| 3 | -4.36706 | 2.40172E-07 | -6.26103E-11 | 1.19752E-14 | -3.09581E-18 | 4.98485E-23 |
| 8 | 0.0974715 | 3.89494E-08 | -3.58095E-11 | 5.26921E-14 | -2.23537E-17 | 0 |
| 18 | -0.211573 | -1.55911E-07 | -1.89445E-10 | 3.5125E-13 | -3.7923E-16 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 4 | -4.98533E-05 | 2.94123E-09 | -1.15774E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390.43 | mm | 1.56 | printed | lens table of Numerical Example 3 |
| bf | paraxial image distance from the last surface |  | 57.21 | mm | 0.229 | printed | Numerical Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

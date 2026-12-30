# Telephoto lens with a diffractive surface, 291.65 mm, f/4.1

- lens: US8988792B2/example-3
- source: US8988792B2
- example: Example 3, in text.md
- type: camera lens, telephoto
- elements: 17
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 291.65
- f_number: 4.1
- half_field_deg: 4.25
- wavelength_um: 0.5876
- reading: AI

## Description

A long camera lens by Nikon. A diffractive surface between two elements takes away part of the color
error, so the lens can be short and light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.854 | 12.06 | 1.4875 / 70.4 | element 1 |
| 2 | -257.102 | 0.15 | air |  |
| 3 | 63.888 | 9.22 | 1.4875 / 70.4 | element 2 |
| 4 | 252.914 | 2.77 | air |  |
| 5 | -756.295 | 2.5 | 1.7015 / 41.2 | element 3 |
| 6 | 101.4 | 0.1 | 1.5278 / 33.4 | element 4 |
| 7 | 101.4 | 0.1 | 1.5571 / 50.0 | diffractive, element 5 |
| 8 | 101.4 | 0.15 | air |  |
| 9 | 52.645 | 8.65 | 1.4875 / 70.4 | element 6 |
| 10 | 186.838 | 1.06 | air |  |
| 11 | 39.633 | 4.21 | 1.6477 / 33.8 | element 7 |
| 12 | 29.099 | 24.87 | air |  |
| 13 | -4126.337 | 2.05 | 1.8467 / 23.8 | element 8 |
| 14 | -198.225 | 1.36 | 1.5638 / 60.7 | element 9 |
| 15 | 45.285 | 22.66 | air |  |
| 16 | infinity | 7.96 | air | stop |
| 17 | -367.329 | 1 | 1.8467 / 23.8 | element 10 |
| 18 | 42.139 | 3.82 | 1.6200 / 36.3 | element 11 |
| 19 | -55.046 | 1 | air |  |
| 20 | 128.741 | 4.96 | 1.7283 / 28.5 | element 12 |
| 21 | -29.702 | 1 | 1.6700 / 47.2 | element 13 |
| 22 | 557.255 | 0.68 | air |  |
| 23 | -135.519 | 1 | 1.8830 / 40.8 | element 14 |
| 24 | 41.443 | 1.5 | air |  |
| 25 | 55.304 | 4.45 | 1.6200 / 36.3 | element 15 |
| 26 | -36.951 | 1.06 | 1.8830 / 40.8 | element 16 |
| 27 | 832.057 | 10.23 | air |  |
| 28 | 56.156 | 3.59 | 1.5407 / 47.2 | element 17 |
| 29 | 11740.53 | 56.27 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 |
|---|---|---|
| 7 | -8.605E-05 | -1.979E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 291.65 | mm | 1.17 | printed | lens table of Table 3 |
| bf | paraxial image distance from the last surface |  | 56.27 | mm | 0.225 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- C2 and C4 here are the C1 and C2 of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.

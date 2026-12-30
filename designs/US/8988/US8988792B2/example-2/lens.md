# Telephoto lens with a diffractive surface, 291.04 mm, f/4.1

- lens: US8988792B2/example-2
- source: US8988792B2
- example: Example 2, in text.md
- type: camera lens, telephoto
- elements: 18
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 291.04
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
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.99 | 10.13 | 1.7243 / 46.0 | element 1 |
| 2 | 14513.032 | 0.15 | air |  |
| 3 | 113.223 | 4.09 | 1.5168 / 64.1 | element 2 |
| 4 | 133.781 | 0.1 | 1.5278 / 33.4 | element 3 |
| 5 | 133.781 | 0.1 | 1.5571 / 50.0 | diffractive, element 4 |
| 6 | 133.781 | 0.15 | air |  |
| 7 | 65.2 | 12 | 1.4875 / 70.4 | element 5 |
| 8 | -343.15 | 3 | 1.8108 / 29.4 | element 6 |
| 9 | 130.199 | 15.25 | air |  |
| 10 | 39.04 | 2.2 | 1.8671 / 36.8 | element 7 |
| 11 | 25.522 | 11.15 | 1.4875 / 70.4 | element 8 |
| 12 | 501.499 | 5.5 | air |  |
| 13 | 296.544 | 1.5 | 1.8794 / 38.2 | element 9 |
| 14 | 28.025 | 4.1 | air |  |
| 15 | -135.618 | 3.08 | 1.7664 / 25.8 | element 10 |
| 16 | -47.76 | 1.2 | 1.6635 / 49.2 | element 11 |
| 17 | 25.863 | 4.06 | 1.8467 / 23.8 | element 12 |
| 18 | 72.963 | 7 | air |  |
| 19 | 60.989 | 5.12 | 1.4905 / 68.1 | element 13 |
| 20 | -42.595 | 1.2 | 1.8830 / 40.8 | element 14 |
| 21 | -78.784 | 3 | air |  |
| 22 | infinity | 1.6 | air | stop |
| 23 | 308.686 | 1.5 | 1.8763 / 36.1 | element 15 |
| 24 | 37.619 | 4.79 | 1.5590 / 41.0 | element 16 |
| 25 | -40.022 | 7 | air |  |
| 26 | -45.886 | 1.17 | 1.8830 / 40.8 | element 17 |
| 27 | 182.232 | 22.57 | air |  |
| 28 | 95.044 | 4.29 | 1.6421 / 31.4 | element 18 |
| 29 | -193.719 | 53 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 |
|---|---|---|
| 5 | -7.024E-05 | 5.06E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 291.04 | mm | 1.16 | printed | lens table of Table 2 |
| bf | paraxial image distance from the last surface |  | 53 | mm | 0.212 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- C2 and C4 here are the C1 and C2 of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.

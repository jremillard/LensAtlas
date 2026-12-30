# Telephoto lens with a diffractive surface, 291 mm, f/4.1

- lens: US8988792B2/example-1
- source: US8988792B2
- example: Example 1, in text.md
- type: camera lens, telephoto
- elements: 18
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 291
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
| 1 | 222.223 | 6.51 | 1.6968 / 55.5 | element 1 |
| 2 | -1018.757 | 0.25 | air |  |
| 3 | 94.019 | 6.7 | 1.5168 / 64.1 | element 2 |
| 4 | 201.901 | 0.2 | 1.5278 / 33.4 | element 3 |
| 5 | 201.901 | 0.2 | 1.5571 / 50.0 | diffractive, element 4 |
| 6 | 201.901 | 1.23 | air |  |
| 7 | 62.102 | 10.5 | 1.4875 / 70.4 | element 5 |
| 8 | 452.388 | 3 | 1.7495 / 35.3 | element 6 |
| 9 | 138.578 | 22.74 | air |  |
| 10 | 60.577 | 2 | 1.8038 / 33.9 | element 7 |
| 11 | 29.653 | 9.4 | 1.4875 / 70.4 | element 8 |
| 12 | 352.726 | 3.99 | air |  |
| 13 | 381.762 | 1.68 | 1.8467 / 23.8 | element 9 |
| 14 | -324.449 | 1.15 | 1.6584 / 50.9 | element 10 |
| 15 | 40.263 | 19.61 | air |  |
| 16 | infinity | 7.8 | air | stop |
| 17 | -73.93 | 1 | 1.8467 / 23.8 | element 11 |
| 18 | 77.336 | 3.31 | 1.6727 / 32.1 | element 12 |
| 19 | -46.458 | 1.65 | air |  |
| 20 | 174.607 | 2.72 | 1.8467 / 23.8 | element 13 |
| 21 | -37.433 | 1 | 1.8830 / 40.8 | element 14 |
| 22 | 41.156 | 1.27 | air |  |
| 23 | -335.567 | 0.8 | 1.8830 / 40.8 | element 15 |
| 24 | 97.108 | 3.5 | air |  |
| 25 | 88.419 | 5.11 | 1.6200 / 36.3 | element 16 |
| 26 | -27.129 | 1 | 1.8830 / 40.8 | element 17 |
| 27 | -88.112 | 11.85 | air |  |
| 28 | 70.183 | 4.76 | 1.5796 / 53.7 | element 18 |
| 29 | -214.607 | 54.79 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 |
|---|---|---|
| 5 | -6.049E-05 | 9.191E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 291 | mm | 1.16 | printed | lens table of Table 1 |
| bf | paraxial image distance from the last surface |  | 54.79 | mm | 0.219 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- C2 and C4 here are the C1 and C2 of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.

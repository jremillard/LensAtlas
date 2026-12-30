# Wide-angle lens, 10 elements, 24.5 mm, f/2.9, diffractive

- lens: US8194319B2/example-4
- source: US8194319B2
- example: Fourth Numerical Example, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.5
- f_number: 2.9
- half_field_deg: 46.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon from the patent "Optical system and optical apparatus including the
same". A layer of resin filled with tiny particles of titanium oxide (index 1.70877, Abbe number
21.6) and a diffractive face together correct the color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.1668 | 3.74 | 1.69680 / 55.53 | element 1 |
| 2 | 160.5431 | 0.15 | air |  |
| 3 | 44.7659 | 2.12 | 1.80610 / 40.93 | element 2 |
| 4 | 16.2129 | 5.75 | air |  |
| 5 | 18.7865 | 1.87 | 1.80518 / 25.42 | element 3 |
| 6 | 21.4346 | 3.96 | air |  |
| 7 | 22.0539 | 1.84 | 1.79952 / 42.22 | element 4 |
| 8 | 10.732 | 2.47 | air |  |
| 9 | 57.5666 | 1.46 | 1.80518 / 25.42 | element 5 |
| 10 | -165.6136 | 0.34 | air |  |
| 11 | -944.0887 | 2.74 | 1.54814 / 45.78 | element 6 |
| 12 | 125.3176 | 4.2 | air |  |
| 13 | infinity | 0.52 | air | stop |
| 14 | 37.8326 | 7.63 | 1.83400 / 37.16 | element 7 |
| 15 | -19.3073 | 2.49 | air |  |
| 16 | -18.9022 | 3.89 | 1.84666 / 23.94 | element 8 |
| 17 | 29.3359 | 0.48 | 1.70877 / 21.63 | resin layer, diffractive |
| 18 | 41.0331 | 1.09 | air |  |
| 19 | -77.6469 | 2.79 | 1.56384 / 60.67 | element 10 |
| 20 | -16.1002 | 0.16 | air |  |
| 21 | -392.9321 | 2.44 | 1.58913 / 61.13 | element 11 |
| 22 | -26.982 | 37.19 | air | to the image |

Materials are index / Abbe number.

| surface | C2 |
|---|---|
| 17 | -1.76518E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.5 | mm | 0.098 | printed | lens table of Fourth Numerical Example in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.19 | mm | 0.1 | printed | lens table of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The phase term C1 of the patent is C2 here. It counts as an added optical path in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

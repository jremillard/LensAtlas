# Zoom lens for a projector, 14 elements, 28.81 to 34.43 mm, f/1.6 to f/2.1, diffractive

- lens: US8064145B2/example-3
- source: US8064145B2
- example: Numerical Example 3, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.81 to 34.43
- f_number: 1.6 to 2.1
- half_field_deg: 23.455 to 19.955
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for three liquid crystal panels by Canon from the patent "Optical system and
optical apparatus using the same". It has 14 elements. A diffractive face and one very dispersive
thin element correct the color errors.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.81 | 1.6 | 23.455 | 3.9 | 7.91 | 1.85 | 11.25 | 0.5 |
| 2 | 31.26 | 1.98 | 21.795 | 2.8 | 5.73 | 3.42 | 10.1 | 3.36 |
| 3 | 34.43 | 2.1 | 19.955 | 1.75 | 2.5 | 5.15 | 8.9 | 7.11 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.184 | 3.07 | 2.00330 / 28.3 | element 1 |
| 2 | 230.128 | 0.8 | 1.51035 / 34.5 | element 2 |
| 3 | 539.08 | 0.15 | air |  |
| 4 | 40.603 | 1.5 | 1.88300 / 40.8 | element 3 |
| 5 | 21.337 | 5.94 | air |  |
| 6 | -64.906 | 1.5 | 1.92286 / 18.9 | element 4 |
| 7 | 61.843 | d7 | air |  |
| 8 | -1540.116 | 2.99 | 2.00330 / 28.3 | element 5 |
| 9 | -50.003 | 0.15 | air |  |
| 10 | 45.893 | 1.5 | 1.51633 / 64.1 | element 6 |
| 11 | 20.043 | 3.2 | 1.92286 / 18.9 | element 7 |
| 12 | 38.067 | d12 | air |  |
| 13 | infinity | 0 | air |  |
| 14 | 25.164 | 3.92 | 1.60562 / 43.7 | element 8 |
| 15 | -317.341 | d15 | air |  |
| 16 | infinity | 0.51 | air | stop |
| 17 | -188.952 | 1.5 | 1.84666 / 23.8 | element 9 |
| 18 | 36.271 | d18 | air |  |
| 19 | -18.41 | 1.5 | 1.84666 / 23.8 | element 10 |
| 20 | 67.817 | 6.4 | 1.60300 / 65.4 | element 11 |
| 21 | -23.038 | 0.15 | air |  |
| 22 | -359.81 | 4.19 | 2.00330 / 28.3 | element 12 |
| 23 | -41.751 | d23 | air |  |
| 24 | 65.675 | 3.19 | 1.88300 / 40.8 | element 13 |
| 25 | 302.281 | 2.84 | 1.83481 / 42.7 | diffractive, element 14, diffractive |
| 26 | -152.148 | 1.82 | air |  |
| 27 | infinity | 25.57 | air |  |
| 28 | infinity | 0 | air |  |
| 29 | infinity | 2.6 | 1.51633 / 64.1 | cover glass |
| 30 | infinity | 6 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 25 | -3.12518E-04 | 2.8603E-07 | -4.12902E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.81 | mm | 0.115 | printed | lens table of Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 31.26 | mm | 0.125 | printed | lens table of Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 34.43 | mm | 0.138 | printed | lens table of Numerical Example 3 in text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 6 | mm | 0.2 | printed | lens table of Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The phase terms C1, C2, C3 of the patent are C2, C4, C6 here. They count as an added optical path
  in mm: with that sign the printed focal lengths follow.
- The prism, surface 27, is printed as 41.50 mm thick. With it the image falls 16 mm in front of the
  last glass at all three settings, instead of 6.0 mm behind it, although all printed focal lengths
  follow. No other single value of the table moves the image to its place. The 25.57 mm used here
  (41.50 divided by the index 1.62299) puts the image there. The printed total length of 122.33 mm
  holds with 41.50 only, so the right value is not proven.
- The table was read by an AI from the text of the patent and traced before it was taken.

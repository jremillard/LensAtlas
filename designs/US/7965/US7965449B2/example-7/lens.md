# Projection lens, 14 elements, 9.7 mm, f/2.1

- lens: US7965449B2/example-7
- source: US7965449B2
- example: Table 7 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 9.7
- f_number: 2.1
- half_field_deg: 50.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 14 elements and 4 aspheric surfaces. The focal length is 9.7 mm at f/2.1, with a half field of
50.7 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d6 | d9 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 9.7 | infinity | 2.1 | 50.7 | 19.39 | 27.6 | 0.005723226 |
| 2 | 9.7 | 1200 | 2.1 | 50.7 | 17.81 | 29.18 | 0.002892717 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.431 | 7 | 1.491 / 57.6 | element 1, asphere |
| 2 | -444.555 | 9.77 | air | asphere |
| 3 | 40.83 | 2.2 | 1.5168 / 64.2 | element 2 |
| 4 | 25.056 | 7.56 | air |  |
| 5 | 124.236 | 1.8 | 1.84666 / 23.8 | element 3 |
| 6 | 18.659 | d6 | air |  |
| 7 | -24.262 | 1.5 | 1.64 / 60.2 | element 4 |
| 8 | 154.289 | 5 | 1.64769 / 33.8 | element 5 |
| 9 | -31.952 | d9 | air |  |
| 10 | 47.14 | 3.14 | 1.84666 / 23.8 | element 6 |
| 11 | -592.417 | -1 | air |  |
| 12 | infinity | 12.54 | air | stop |
| 13 | 26.466 | 1.2 | 1.83481 / 42.7 | element 7 |
| 14 | 17.241 | 9.18 | 1.48749 / 70.4 | element 8 |
| 15 | -29.88 | 0.1 | air |  |
| 16 | -28.572 | 1.91 | 1.83481 / 42.7 | element 9 |
| 17 | 26.466 | 7.58 | 1.5168 / 64.2 | element 10 |
| 18 | -31.749 | 2.19 | air |  |
| 19 | 2819.547 | 3.2 | 1.51007 / 56.2 | element 11, asphere |
| 20 | -199.982 | 2.36 | air | asphere |
| 21 | -153.239 | 1.5 | 1.84666 / 23.8 | element 12 |
| 22 | 34.392 | 6.5 | 1.497 / 81.6 | element 13 |
| 23 | -64.656 | 0.4 | air |  |
| 24 | 51.11 | 8.39 | 1.497 / 81.6 | element 14 |
| 25 | -35.621 | 12.2 | air |  |
| 26 | infinity | 26.3 | 1.51633 / 64.1 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2 | 1.5318657E-04 | 1.9321882E-05 | -6.029028E-07 | 3.1844727E-09 | 1.1173903E-10 | -3.8537479E-13 | -1.9362079E-14 | -1.5270533E-16 | -1.0859243E-19 | 8.3988601E-20 | 0 | 0 | 0 | 0 |
| 2 | -4.7978309 | 1.9317991E-04 | 9.9369147E-06 | -1.0652132E-07 | -4.7427467E-09 | -6.069529E-11 | 4.3830166E-13 | 3.8305432E-14 | 6.0745261E-16 | 8.1734549E-18 | -4.6106932E-19 | 0 | 0 | 0 | 0 |
| 19 | -1 | 0 | 2.2305105E-05 | -4.411517E-06 | 1.3744741E-07 | 4.2425789E-08 | -3.0630131E-09 | -3.0084105E-11 | 6.0710895E-12 | -1.27125E-15 | -9.1140151E-17 | 8.7683268E-19 | 1.2258625E-17 | 1.2270031E-18 | -1.7414832E-19 |
| 20 | -1 | 0 | 3.1008126E-05 | -4.6572069E-06 | 2.934426E-07 | 5.0516014E-09 | 8.0491557E-10 | -2.2535839E-10 | 1.0065481E-11 | -1.3089441E-14 | -4.3958972E-16 | 2.4644766E-17 | 1.1163976E-18 | 2.4224543E-18 | -1.9988236E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.7 | mm | 0.0388 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 9.7 | mm | 0.0388 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two focus settings: an object at infinity and at 1.2 m. The spaces d6 and d9 change.
- The table was read by an AI from the text of the patent and traced before it was taken.

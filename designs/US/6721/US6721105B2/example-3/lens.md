# Zoom lens for a digital camera, 12 elements, 9.17034 to 69.0421 mm, f/2.94 to 4.6

- lens: US6721105B2/example-3
- source: US6721105B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 9.17034 to 69.0421
- f_number: 2.94 to 4.6
- half_field_deg: 32.99 to 4.63
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a digital still camera with a small sensor, with five groups of positive,
negative, positive, positive and positive power. 12 elements, 1 aspheric surface.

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
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | magnification | F-number | half field (deg) | d5 | d11 | d18 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.17034 | infinity | not given | 2.94 | 32.99 | 2 | 27.01938 | 5.66133 | 2.39541 | 4.42781 | 1.6145 |
| 2 | 26.97238 | infinity | not given | 3.86 | 11.66 | 19.85258 | 11.2975 | 1.57321 | 14.2561 | 4.42781 | 1.6109 |
| 3 | 69.04205 | infinity | not given | 4.6 | 4.63 | 33.07754 | 2.05 | 1.21501 | 22.68458 | 4.42781 | 1.607 |
| 4 | not given | 412.745 | -0.02101 | not given | not given | 2 | 27.01938 | 5.66133 | 1.99947 | 4.82375 | 1.6145 |
| 5 | not given | 402.846 | -0.0563 | not given | not given | 19.85258 | 11.2975 | 1.57321 | 11.37514 | 7.30877 | 1.6109 |
| 6 | not given | 390.802 | -0.12209 | not given | not given | 33.07754 | 2.05 | 1.21501 | 10.3227 | 16.78969 | 1.607 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.3025 | 1.3 | 1.846660 / 23.78 | element 1 |
| 2 | 54.6061 | 3.8163 | 1.729160 / 54.66 | element 2 |
| 3 | -360.8574 | 0.1 | air |  |
| 4 | 39.1502 | 2.9619 | 1.497000 / 81.61 | element 3 |
| 5 | 109.2867 | d5 | air |  |
| 6 | 152.0085 | 1.2 | 1.804000 / 46.58 | element 4 |
| 7 | 10.7469 | 3.8839 | air |  |
| 8 | -31.5152 | 1 | 1.640000 / 60.09 | element 5 |
| 9 | 20.2609 | 0.9427 | air |  |
| 10 | 18.8173 | 2.2482 | 1.846660 / 23.78 | element 6 |
| 11 | 171.9617 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 20.7359 | 2.8563 | 1.497000 / 81.61 | element 7 |
| 14 | -34.788 | 2.0251 | air |  |
| 15 | 12.0905 | 5.5 | 1.719990 / 50.24 | element 8 |
| 16 | 34.4953 | 0.7228 | air |  |
| 17 | -39.2689 | 0.9 | 1.721510 / 29.23 | element 9 |
| 18 | 10.9866 | d18 | air |  |
| 19 | 17.9774 | 0.9 | 1.834810 / 42.72 | element 10 |
| 20 | 9.234 | 5.0457 | 1.583130 / 59.44 | element 11 |
| 21 | -31.1087 | d21 | air | asphere |
| 22 | 20.2266 | 2.9734 | 1.487490 / 70.24 | element 12 |
| 23 | 319.8053 | d23 | air |  |
| 24 | infinity | 2.76 | 1.516330 / 64.22 | filter or cover plate |
| 25 | infinity | 2 | air |  |
| 26 | infinity | 0.5 | 1.516330 / 64.22 | filter or cover plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | 2.348E-05 | -7.2353E-07 | 2.6794E-08 | -5.4851E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.17034 | mm | 0.0367 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 26.97238 | mm | 0.1079 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 69.04205 | mm | 0.2762 | printed | Table 3 in text.md |
| magnification_4 | magnification | position 4 | -0.02101 | 1 | 0.00013 | printed | Table 3 in text.md |
| magnification_5 | magnification | position 5 | -0.0563 | 1 | 0.00034 | printed | Table 3 in text.md |
| magnification_6 | magnification | position 6 | -0.12209 | 1 | 0.00073 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The row of surface 24 is printed without a radius. It is the flat front face of a filter.
- The patent prints 19.35258 for d5 at the middle near position. It is 19.85258 as at infinity: with
  it the image stays in place and the magnification is the printed -0.0563.
- Positions 4 to 6 are the settings for an object 500 mm from the image, focused with the fourth
  lens group. The object distance is 500 mm less the length of the lens. The printed magnifications
  follow to 4 digits.
- The patent does not print the distance of the image. The last thickness is calculated: 1.615,
  1.611, 1.607, 1.615, 1.611, 1.607 mm at the 6 positions. It stays the same, which supports the
  table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

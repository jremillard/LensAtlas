# Projection lens, 11 elements, 28.7 to 34.15 mm, f/2.04 to 2.34

- lens: US6741398B2/example-2
- source: US6741398B2
- example: Numerical Example 2 in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 34.15
- f_number: 2.04 to 2.34
- half_field_deg: 23.535 to 20.105
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens system, image projecting and
image pick-up devices using the same". It has 11 elements with spherical surfaces only. The focal
length is 28.7 to 34.15 mm at f/2.04 to 2.34, with a half field of 23.535 to 20.105 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the d line, first
  order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d11 | d13 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 2.04 | 23.535 | 5.55 | 0.5 | 1.09 | 10.01 | 2.512107 |
| 2 | 31.3 | not given | not given | 4.49 | 0.8 | 4.72 | 7.15 | 2.511507 |
| 3 | 34.15 | 2.34 | 20.105 | 3.67 | 0.75 | 8.2 | 4.53 | 2.513933 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.885 | 3.81 | 1.88481 / 36.8 | element 1 |
| 2 | -1448.483 | 0.15 | air |  |
| 3 | 30.137 | 1.5 | 1.48849 / 70.4 | element 2 |
| 4 | 14.417 | 2.61 | air |  |
| 5 | 40.354 | 1.5 | 1.48849 / 70.4 | element 3 |
| 6 | 26.15 | d6 | air |  |
| 7 | -27.2 | 1.5 | 1.6901 / 29.4 | element 4 |
| 8 | -98.627 | d8 | air |  |
| 9 | 26.562 | 2.31 | 1.82926 / 45.4 | element 5 |
| 10 | 5462.617 | 0.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -27.495 | 1.5 | 1.52077 / 67.2 | element 6 |
| 13 | 57.586 | d13 | air |  |
| 14 | -132.244 | 1.5 | 1.8578 / 23 | element 7 |
| 15 | 31.436 | 4.22 | 1.58998 / 62.1 | element 8 |
| 16 | -88.921 | 0.15 | air |  |
| 17 | -366.881 | 3.36 | 1.87714 / 41.8 | element 9 |
| 18 | -39.369 | 0.5 | air | diffractive |
| 19 | 64.293 | 4.77 | 1.88959 / 41 | element 10 |
| 20 | -64.359 | 5.14 | air |  |
| 21 | infinity | 41.5 | 1.62528 / 58.2 | element 11 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 18 | -3.6599E-04 | 8.9855E-07 | -2.5559E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 31.3 | mm | 0.125 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 34.15 | mm | 0.137 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- The screen is on the left, the image chip on the right behind the block of the color-separating
  prism.
- The table was read by an AI from the text of the patent and traced before it was taken.

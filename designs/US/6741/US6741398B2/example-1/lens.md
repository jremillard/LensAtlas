# Projection lens, 12 elements, 28.7 to 34.15 mm, f/2.04 to 2.34

- lens: US6741398B2/example-1
- source: US6741398B2
- example: Numerical Example 1 in text.md
- type: projection lens
- elements: 12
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
image pick-up devices using the same". It has 12 elements with spherical surfaces only. The focal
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
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d15 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 2.04 | 23.535 | 3.48 | 0.5 | 2.74 | 9.13 | 2.491901 |
| 2 | 31.3 | not given | not given | 2.83 | 1.33 | 5.52 | 6.17 | 2.490978 |
| 3 | 34.15 | 2.34 | 20.105 | 2.62 | 1.47 | 8.2 | 3.56 | 2.491529 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.85 | 3.11 | 1.88572 / 37.5 | element 1 |
| 2 | -220.262 | 0.15 | air |  |
| 3 | 35.733 | 1.5 | 1.48849 / 70.4 | element 2 |
| 4 | 15.053 | 2.92 | air |  |
| 5 | 69.302 | 1.5 | 1.49648 / 69.5 | element 3 |
| 6 | 33.02 | d6 | air |  |
| 7 | -7158.52 | 1.86 | 1.8578 / 23 | element 4 |
| 8 | -49.732 | 0.56 | air |  |
| 9 | -27.197 | 1.5 | 1.8578 / 23 | element 5 |
| 10 | -296.581 | d10 | air |  |
| 11 | 22.329 | 2.65 | 1.71151 / 43 | element 6 |
| 12 | 23227.51 | 0.3 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -28.984 | 1.5 | 1.51684 / 67.5 | element 7 |
| 15 | 34.243 | d15 | air |  |
| 16 | -92.572 | 1.5 | 1.8578 / 23 | element 8 |
| 17 | 39.308 | 4.95 | 1.69667 / 54.5 | element 9 |
| 18 | -43.432 | 0.15 | air |  |
| 19 | 448.13 | 3.81 | 1.85641 / 43.2 | element 10 |
| 20 | -44.609 | 0.5 | air | diffractive |
| 21 | 90.756 | 3.59 | 1.85663 / 43.2 | element 11 |
| 22 | -107.613 | 5.14 | air |  |
| 23 | infinity | 41.5 | 1.62528 / 58.2 | element 12 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 20 | -3.5318E-04 | 5.3157E-07 | 3.0893E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 31.3 | mm | 0.125 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 34.15 | mm | 0.137 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- The screen is on the left, the image chip on the right behind the block of the color-separating
  prism.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 14 elements, 72 to 292 mm, f/4.12 to 5.88

- lens: US6865027B2/example-2
- source: US6865027B2
- example: Numerical Example 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 292
- f_number: 4.12 to 5.88
- half_field_deg: 16.5 to 4.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the same". It has
14 elements with spherical surfaces only. The focal length is 72 to 292 mm at f/4.12 to 5.88, with a
half field of 16.5 to 4.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the d line, first
  order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72 | 4.12 | 16.5 | 4.76 | 42.74 | 0.8 | 15.1 | 39.02689 |
| 2 | 135 | not given | not given | 15.27 | 22.56 | 3.3 | 10.98 | 72.97142 |
| 3 | 292 | 5.88 | 4.4 | 71.34 | 2.7 | 7.76 | 0.87 | 74.76552 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.751 | 2 | 1.834 / 37.2 | element 1 |
| 2 | 42.666 | 9.5 | 1.52542 / 84.5 | element 2, diffractive |
| 3 | -583.519 | d3 | air |  |
| 4 | -90.732 | 1.8 | 1.7725 / 49.6 | element 3 |
| 5 | 29.89 | 4.25 | air |  |
| 6 | -49.894 | 1.52 | 1.85026 / 32.3 | element 4 |
| 7 | -66.233 | 0.15 | air |  |
| 8 | 50.216 | 3.8 | 1.68893 / 31.1 | element 5 |
| 9 | -120.953 | d9 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | 44.742 | 3.02 | 1.81554 / 44.4 | element 6 |
| 12 | 141.141 | 5.44 | air |  |
| 13 | 213.11 | 1.5 | 1.834 / 37.2 | element 7 |
| 14 | 33.454 | 6.32 | 1.48749 / 70.2 | element 8 |
| 15 | -37.184 | d15 | air |  |
| 16 | 140.03 | 4.44 | 1.48749 / 70.2 | element 9 |
| 17 | -27.204 | 1.5 | 1.834 / 37.2 | element 10 |
| 18 | -134.558 | 0.15 | air |  |
| 19 | 39.629 | 2.92 | 1.6516 / 58.5 | element 11 |
| 20 | 587.723 | d20 | air |  |
| 21 | -6905.36 | 1.5 | 1.83481 / 42.7 | element 12 |
| 22 | 28.786 | 1.41 | air |  |
| 23 | -1024.889 | 1.5 | 1.804 / 46.6 | element 13 |
| 24 | 24.322 | 2.87 | 1.84666 / 23.8 | element 14 |
| 25 | 139.823 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -6.3908E-05 | 1.4616E-08 | -1.2917E-11 | -6.3754E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- Misprint corrected: r19 is printed as 38.629. With it the focal lengths are 67.9, 124.9 and 279.5;
  39.629 gives the printed 72, 135 and 292 within 0.04 %. (Another single change, r18 = -144.558,
  gives them within 0.12 %.)
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 13 elements, 72 to 292 mm, f/4.12 to 5.88

- lens: US6865027B2/example-1
- source: US6865027B2
- example: Numerical Example 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 292
- f_number: 4.12 to 5.88
- half_field_deg: 16.5 to 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the same". It has
13 elements with spherical surfaces only. The focal length is 72 to 292 mm at f/4.12 to 5.88, with a
half field of 16.5 to 4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72 | 4.12 | 16.5 | 5.12 | 45.62 | 0.8 | 17.72 | 38.9573 |
| 2 | 135 | not given | not given | 8.81 | 25.9 | 5.46 | 12.61 | 79.70151 |
| 3 | 292 | 5.88 | 4 | 64.02 | 8.52 | 10.12 | 0.8 | 79.73511 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.743 | 2 | 1.85026 / 32.3 | element 1 |
| 2 | 53.695 | 7.22 | 1.48749 / 70.2 | element 2, diffractive |
| 3 | 1845.21 | 0.15 | air |  |
| 4 | 127.374 | 3.53 | 1.48749 / 70.2 | element 3 |
| 5 | 1089.863 | d5 | air |  |
| 6 | -102.684 | 1.8 | 1.726 / 53.6 | element 4 |
| 7 | 29.654 | 6.63 | air |  |
| 8 | 42.638 | 3.11 | 1.7552 / 27.5 | element 5 |
| 9 | 167.276 | d9 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | 90.981 | 1.69 | 1.68893 / 31.1 | element 6 |
| 12 | 48.39 | 6.23 | 1.48749 / 70.2 | element 7 |
| 13 | -41.362 | d13 | air |  |
| 14 | 61.541 | 5.22 | 1.48749 / 70.2 | element 8 |
| 15 | -35.407 | 1.5 | 1.834 / 37.2 | element 9 |
| 16 | -288.82 | 0.15 | air |  |
| 17 | 47.726 | 3.42 | 1.48749 / 70.2 | element 10 |
| 18 | -206.488 | d18 | air |  |
| 19 | 102.93 | 1.5 | 1.83481 / 42.7 | element 11 |
| 20 | 26.921 | 1.46 | air |  |
| 21 | 2517.649 | 1.5 | 1.81554 / 44.4 | element 12 |
| 22 | 24.215 | 2.64 | 1.84666 / 23.8 | element 13 |
| 23 | 89.707 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -5.1444E-05 | 1.0024E-08 | -3.1463E-12 | -3.5462E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- Misprint corrected: r14 is printed as 81.541. With it the focal lengths are 108.6, 258 and 402; of
  all changes of one digit only 61.541 gives the printed 72, 135 and 292 (within 0.1 %).
- The table was read by an AI from the text of the patent and traced before it was taken.

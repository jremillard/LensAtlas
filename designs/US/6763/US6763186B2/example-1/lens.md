# Zoom lens, 14 elements, 7.83 to 76 mm, f/2.88 to 4

- lens: US6763186B2/example-1
- source: US6763186B2
- example: First Numerical Example in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.83 to 76
- f_number: 2.88 to 4
- half_field_deg: 29.85 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, and camera incorporating such zoom
lens". It has 14 elements and 2 aspheric surfaces. The focal length is 7.83 to 76 mm at f/2.88 to 4,
with a half field of 29.85 to 3.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the d line, first
  order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.83 | 2.88 | 29.85 | 0.9 | 33.01 | 12.79 | 4 | 5.696871 |
| 2 | 35.95 | not given | not given | 25.13 | 8.78 | 7.01 | 9.78 | 5.698651 |
| 3 | 76 | 4 | 3.4 | 31.96 | 1.95 | 12.32 | 4.47 | 5.69663 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.64 | 2 | 1.84666 / 23.9 | element 1 |
| 2 | 39 | 7.1 | 1.603112 / 60.7 | element 2, diffractive |
| 3 | 2270.562 | 0.2 | air |  |
| 4 | 37.5 | 4.2 | 1.696797 / 55.5 | element 3 |
| 5 | 99.491 | d5 | air |  |
| 6 | 55.599 | 1 | 1.834 / 37.2 | element 4 |
| 7 | 8.768 | 5 | air |  |
| 8 | -26.341 | 0.9 | 1.743997 / 44.8 | element 5 |
| 9 | 373.706 | 0.45 | air |  |
| 10 | 15.696 | 3.3 | 1.84666 / 23.9 | element 6 |
| 11 | -77.415 | 0.7 | 1.666718 / 48.3 | element 7 |
| 12 | 19.552 | d12 | air |  |
| 13 | infinity | 2.7 | air | stop |
| 14 | 14.364 | 2.8 | 1.583126 / 59.4 | element 8, asphere |
| 15 | 54.7 | 3.48 | air |  |
| 16 | 45.123 | 0.75 | 1.761821 / 26.5 | element 9 |
| 17 | 17.413 | 0.58 | air |  |
| 18 | 44.914 | 2.4 | 1.51633 / 64.1 | element 10 |
| 19 | -22.358 | 1.69 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 16.227 | 2.6 | 1.772499 / 49.6 | element 11 |
| 22 | -474.882 | 0.6 | 1.84666 / 23.8 | element 12 |
| 23 | 24.619 | 0.62 | air |  |
| 24 | 168.283 | 2.8 | 1.583126 / 59.4 | element 13 |
| 25 | -48.667 | d25 | air | asphere |
| 26 | infinity | 3.1 | 1.51633 / 64.1 | element 14 |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -5.42502 | 1.81048E-04 | -1.78033E-06 | 1.47258E-08 |
| 25 | -63.4392 | -3.40548E-05 | 5.31934E-07 | -1.98181E-09 |

| surface | C2 | C4 |
|---|---|---|
| 2 | -8.47114E-05 | 9.04678E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.83 | mm | 0.0313 | printed | First Numerical Example in text.md |
| f_2 | focal length | position 2 | 35.95 | mm | 0.144 | printed | First Numerical Example in text.md |
| f_3 | focal length | position 3 | 76 | mm | 0.304 | printed | First Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- In the text the refractive indices have slipped upward, one to each row. They were put back in
  order to the spaces that must be glass; then all printed focal lengths follow within 0.1 % and the
  image stays in place.
- The table was read by an AI from the text of the patent and traced before it was taken.

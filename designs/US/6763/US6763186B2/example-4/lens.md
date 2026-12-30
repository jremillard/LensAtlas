# Zoom lens, 12 elements, 7.42 to 34.91 mm, f/2.88 to 4.58

- lens: US6763186B2/example-4
- source: US6763186B2
- example: Fourth Numerical Example in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.42 to 34.91
- f_number: 2.88 to 4.58
- half_field_deg: 31.25 to 7.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, and camera incorporating such zoom
lens". It has 12 elements and 3 aspheric surfaces. The focal length is 7.42 to 34.91 mm at f/2.88 to
4.58, with a half field of 31.25 to 7.35 degrees. The table gives 3 positions.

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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 7.42 | 2.88 | 31.25 | 1.1 | 31.69 | 3.19 | 3.60689 |
| 2 | 23.62 | not given | not given | 15.49 | 7.42 | 9.15 | 6.832475 |
| 3 | 34.91 | 4.58 | 7.35 | 20.3 | 3.43 | 16.02 | 6.630018 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.33 | 3.4 | 1.51633 / 64.1 | element 1 |
| 2 | 873.438 | d2 | air |  |
| 3 | -239.405 | 0.9 | 1.834807 / 42.7 | element 2 |
| 4 | 30 | 1.1 | 1.834807 / 42.7 | element 3, diffractive |
| 5 | 7.802 | 3.4 | air | asphere |
| 6 | 14.479 | 2.8 | 1.84666 / 23.9 | element 4 |
| 7 | 35.063 | d7 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 9.109 | 2.8 | 1.7433 / 49.3 | element 5, asphere |
| 10 | -187.156 | 0.3 | air |  |
| 11 | 11.105 | 2.4 | 1.696797 / 55.5 | element 6 |
| 12 | 75.822 | 0.7 | 1.84666 / 23.9 | element 7 |
| 13 | 5.68 | d13 | air |  |
| 14 | 26.604 | 2.8 | 1.73077 / 40.5 | element 8, asphere |
| 15 | -8.101 | 0.8 | 1.693501 / 53.2 | element 9 |
| 16 | -64.79 | 3 | air |  |
| 17 | infinity | 1.2 | 1.5168 / 64.2 | element 10 |
| 18 | infinity | 1.56 | 1.55232 / 63.4 | element 11 |
| 19 | infinity | 0.74 | 1.55671 / 58.6 | element 12 |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1.90968 | 3.26932E-04 | -1.51603E-06 | 1.40436E-08 | -8.41287E-11 |
| 9 | -1.44754 | 1.08891E-04 | -3.33866E-07 | -6.03963E-09 | 0 |
| 14 | -19.6997 | 1.10185E-04 | -2.35325E-06 | 3.1884E-08 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 4 | -2.709E-05 | 2.602E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.42 | mm | 0.0297 | printed | Fourth Numerical Example in text.md |
| f_2 | focal length | position 2 | 23.62 | mm | 0.0945 | printed | Fourth Numerical Example in text.md |
| f_3 | focal length | position 3 | 34.91 | mm | 0.14 | printed | Fourth Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- In the text the refractive indices have slipped upward, one to each row. They were put back in
  order to the spaces that must be glass; then all printed focal lengths follow within 0.1 % and the
  image stays in place.
- Lost minus signs: the conic constants of surfaces 5, 9 and 14 are printed as 1.90968, 1.44754 and
  19.6997. With them the light at the edge of the beam misses the focus by 6 mm or more, with the
  minus signs by 0.1 mm or less. The sister example 5 has the minus signs.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 11 elements, 20.74 to 57.68 mm, f/3.9 to 5.9

- lens: US6639721B2/example-3
- source: US6639721B2
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.74 to 57.68
- f_number: 3.9 to 5.9
- half_field_deg: 46.2 to 20.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and optical apparatus using
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 20.74 to 57.68 mm at
f/3.9 to 5.9, with a half field of 46.2 to 20.55 degrees. The table gives 3 positions.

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
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d21 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.74 | 3.9 | 46.2 | 28.42 | 2 | 9.07 | 0 | 38.25972 |
| 2 | 38.05 | not given | not given | 9.67 | 5.81 | 5.26 | 12.72 | 38.27928 |
| 3 | 57.68 | 5.9 | 20.55 | 2.5 | 9.61 | 1.46 | 25.44 | 38.31973 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.067 | 1.7 | 1.83481 / 42.7 | element 1 |
| 2 | 16.671 | 8.87 | air |  |
| 3 | 332.174 | 1.4 | 1.7725 / 49.6 | element 2 |
| 4 | 21.467 | 0.55 | air | asphere |
| 5 | 25.24 | 5 | 1.80518 / 25.4 | element 3 |
| 6 | 122.392 | d6 | air |  |
| 7 | 37.28 | 1.1 | 1.84666 / 23.8 | element 4 |
| 8 | 15.126 | 4.1 | 1.54814 / 45.8 | element 5 |
| 9 | -116.75 | 0.14 | air |  |
| 10 | 22.389 | 3.2 | 1.6968 / 55.5 | element 6 |
| 11 | -96.098 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | -56.661 | 2.2 | 1.78472 / 25.7 | element 7 |
| 14 | -14.925 | 1 | 1.7725 / 49.6 | element 8 |
| 15 | 40.242 | d15 | air |  |
| 16 | -91.173 | 2.5 | 1.55963 / 61.2 | element 9 |
| 17 | -18.943 | 0.15 | air |  |
| 18 | -68.014 | 2.3 | 1.6516 / 58.5 | element 10 |
| 19 | -24.455 | 1.8 | air | diffractive |
| 20 | -18.553 | 1.2 | 1.84666 / 23.8 | element 11 |
| 21 | -39.108 | d21 | air | asphere |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.613883E-05 | -3.55638E-08 | 6.036133E-11 | -3.980541E-13 |
| 21 | 0 | 1.099837E-05 | 4.692114E-08 | 2.794084E-10 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 19 | -3.56038E-04 | -5.04486E-07 | -6.29482E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.74 | mm | 0.083 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 38.05 | mm | 0.152 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 57.68 | mm | 0.231 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- A plane surface without glass behind the stop group (printed as radius 0) is kept, as in the
  table.
- The table was read by an AI from the text of the patent and traced before it was taken.

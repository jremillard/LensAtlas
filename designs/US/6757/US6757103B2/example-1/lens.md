# Zoom lens, 10 elements, 36.04 to 101.79 mm, f/3.87 to 8.28

- lens: US6757103B2/example-1
- source: US6757103B2
- example: Numerical example 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.04 to 101.79
- f_number: 3.87 to 8.28
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical equipment using the
same". It has 10 elements and 1 aspheric surface. The focal length is 36.04 to 101.79 mm at f/3.87
to 8.28. The table gives 3 positions.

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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d7 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36.04 | 3.87 | 1.36 | 3.2 | 15.61 | 4.963981 |
| 2 | 59.97 | 5.73 | 7.1 | 2.99 | 7.11 | 25.16087 |
| 3 | 101.79 | 8.28 | 13.82 | 2.04 | 0.8 | 54.77859 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.37 | 1.6 | 1.805 / 25.43 | element 1 |
| 2 | -149.55 | 0.15 | air | diffractive |
| 3 | 26.859 | 2.87 | 1.603 / 60.7 | element 2 |
| 4 | -123.47 | d4 | air |  |
| 5 | -23.159 | 1.5 | 1.487 / 70.21 | element 3 |
| 6 | 26.804 | 1.6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 412.166 | 1.5 | 1.487 / 70.21 | element 4 |
| 9 | -353.978 | 0.15 | air |  |
| 10 | 14.998 | 2.24 | 1.805 / 25.43 | element 5 |
| 11 | -144.271 | 1.46 | air |  |
| 12 | -205.366 | 1.5 | 1.805 / 25.43 | element 6 |
| 13 | 8.463 | 3.36 | 1.583 / 59.38 | element 7 |
| 14 | -27.168 | d14 | air | asphere |
| 15 | -23.29 | 3.58 | 1.847 / 23.78 | element 8 |
| 16 | -15.101 | 0.15 | air |  |
| 17 | -15.644 | 1.8 | 1.697 / 55.53 | element 9 |
| 18 | -269.034 | 1.95 | air |  |
| 19 | -44.389 | 1.8 | 1.697 / 55.53 | element 10 |
| 20 | -264.549 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 5.791E-05 | 1.525E-07 | -4.842E-09 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -2.11E-05 | -6.322E-07 | 2.292E-09 | -4.317E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.04 | mm | 0.144 | printed | Numerical example 1 in text.md |
| f_2 | focal length | position 2 | 59.97 | mm | 0.24 | printed | Numerical example 1 in text.md |
| f_3 | focal length | position 3 | 101.79 | mm | 0.407 | printed | Numerical example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- The marks *D and *AL stand between two rows. The asphere is surface 14: only there does the light
  on the axis focus. The diffractive surface is taken as surface 2 in the same way; at surface 1 the
  result is nearly the same.
- The table was read by an AI from the text of the patent and traced before it was taken.

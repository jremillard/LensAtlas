# Zoom lens, 11 elements, 20.74 to 57.68 mm, f/3.9 to 5.9

- lens: US7206126B2/embodiment-4
- source: US7206126B2
- example: Numerical Embodiment 4, in text.md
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

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system, and image pick-up apparatus
using the same". It has 11 elements and two aspheric surfaces. The focal length is 20.74 to 57.68 mm
at f/3.9 to 5.9, with a half field of 46.2 to 20.55 degrees. It is a zoom lens for a single-lens
reflex camera, with one diffractive surface against color errors. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: the table with C2, C4 gives the added path difference C2 r² + C4 r⁴ + … in
  mm, with r in mm, at the design wavelength. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 20.74 | 3.9 | 46.2 | 28.45 | 2 | 9.1 | 0 |
| 2 | 38.06 | not given | not given | 9.67 | 5.81 | 5.29 | 12.72 |
| 3 | 57.68 | 5.9 | 20.55 | 2.48 | 9.61 | 1.49 | 25.44 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.973 | 1.7 | 1.83481 / 42.7 | element 1 |
| 2 | 16.768 | 8.93 | air |  |
| 3 | 284.531 | 1.4 | 1.7725 / 49.6 | element 2 |
| 4 | 21.349 | 0.51 | air | asphere |
| 5 | 25.039 | 5 | 1.80518 / 25.4 | element 3 |
| 6 | 118.575 | d6 | air |  |
| 7 | 39.888 | 1.1 | 1.84666 / 23.8 | element 4 |
| 8 | 15.073 | 4.1 | 1.56138 / 45.2 | element 5 |
| 9 | -119 | 0.14 | air |  |
| 10 | 22.375 | 3.2 | 1.713 / 53.9 | element 6 |
| 11 | -100.986 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | -58.782 | 2.2 | 1.78472 / 25.7 | element 7 |
| 14 | -14.943 | 1 | 1.7725 / 49.6 | element 8 |
| 15 | 39.728 | d15 | air |  |
| 16 | -91.898 | 2.5 | 1.56384 / 60.7 | element 9 |
| 17 | -19.232 | 0.15 | air |  |
| 18 | -67.737 | 2.3 | 1.6516 / 58.5 | element 10 |
| 19 | -24.348 | 1.8 | air | diffractive |
| 20 | -18.64 | 1.2 | 1.84666 / 23.9 | element 11 |
| 21 | -39.732 | d21 | air | asphere |
| 22 | infinity | 38.21 | air | flare stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.649386E-05 | -3.382258E-08 | 6.094347E-11 | -4.196492E-13 |
| 21 | 0 | 1.132773E-05 | 5.025068E-08 | 2.865248E-10 | 0 |

Diffractive surface:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 19 | -3.80284E-04 | -5.44838E-07 | -8.98684E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.74 | mm | 0.083 | printed | table of Numerical Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 38.06 | mm | 0.152 | printed | table of Numerical Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 57.68 | mm | 0.231 | printed | table of Numerical Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.21 | mm | 0.06 | printed | "skinf" in the table of the embodiment in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.21 | mm | 0.06 | printed | "skinf" in the table of the embodiment in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.21 | mm | 0.06 | printed | "skinf" in the table of the embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is between two cemented glasses or at the back of a lens, as the table
  marks it. The coefficients C1, C2 and C3 of the text belong to the powers 2, 4 and 6 of the
  height. The design wavelength is the d line, order 1.
- F-number and field are printed for the two ends only.
- The table was read by an AI from the text of the patent and traced before it was taken.

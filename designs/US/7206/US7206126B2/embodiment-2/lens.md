# Zoom lens, 11 elements, 20.61 to 34.08 mm, f/3.6 to 4.6

- lens: US7206126B2/embodiment-2
- source: US7206126B2
- example: Numerical Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.61 to 34.08
- f_number: 3.6 to 4.6
- half_field_deg: 46.4 to 32.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system, and image pick-up apparatus
using the same". It has 11 elements and one aspheric surface. The focal length is 20.61 to 34.08 mm
at f/3.6 to 4.6, with a half field of 46.4 to 32.4 degrees. It is a zoom lens for a single-lens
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d22 |
|---|---|---|---|---|---|---|
| 1 | 20.61 | 3.6 | 46.4 | 10 | 17.82 | 37.73 |
| 2 | 24.4 | not given | not given | 10 | 11.39 | 42.04 |
| 3 | 34.08 | 4.6 | 32.4 | 10 | 1.47 | 53.04 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.822 | 1.7 | 1.7859 / 44.2 | element 1 |
| 2 | 22.118 | d2 | air | asphere |
| 3 | 35.618 | 1.4 | 1.8061 / 41 | element 2 |
| 4 | 17.434 | 6.46 | air |  |
| 5 | 83.209 | 1.3 | 1.7725 / 49.6 | element 3 |
| 6 | 32.124 | 2.8 | air |  |
| 7 | 26.403 | 3 | 1.84666 / 23.8 | element 4 |
| 8 | 57.299 | d8 | air |  |
| 9 | 43.974 | 2.2 | 1.58313 / 59.4 | element 5 |
| 10 | -89.623 | 1.78 | air |  |
| 11 | infinity | 0.92 | air | stop |
| 12 | 37.832 | 6.9 | 1.62606 / 39.2 | element 6 |
| 13 | -86.527 | 3.5 | air |  |
| 14 | -19.067 | 2.5 | 1.84666 / 23.8 | element 7 |
| 15 | -75.79 | 3.8 | 1.7859 / 44.2 | element 8 |
| 16 | -25.448 | 0.2 | air | diffractive |
| 17 | 90.929 | 1.2 | 1.83481 / 42.7 | element 9 |
| 18 | 25.064 | 1.37 | air |  |
| 19 | -1691.37 | 3 | 1.497 / 81.5 | element 10 |
| 20 | -22.297 | 0.2 | air |  |
| 21 | 78.913 | 1.65 | 1.497 / 81.5 | element 11 |
| 22 | 500 | d22 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.795684E-06 | -2.047829E-08 | 5.341714E-11 | -1.574307E-13 |

Diffractive surface:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 16 | -5.32813E-04 | 1.07909E-06 | -8.8638E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.61 | mm | 0.0824 | printed | table of Numerical Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 24.4 | mm | 0.0976 | printed | table of Numerical Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 34.08 | mm | 0.136 | printed | table of Numerical Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.73 | mm | 0.06 | printed | "skinf" in the table of the embodiment in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.04 | mm | 0.06 | printed | "skinf" in the table of the embodiment in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.04 | mm | 0.06 | printed | "skinf" in the table of the embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is between two cemented glasses or at the back of a lens, as the table
  marks it. The coefficients C1, C2 and C3 of the text belong to the powers 2, 4 and 6 of the
  height. The design wavelength is the d line, order 1.
- F-number and field are printed for the two ends only.
- The table was read by an AI from the text of the patent and traced before it was taken.

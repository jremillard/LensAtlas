# Zoom lens, 11 elements, 24.83 to 48.1 mm, f/3.4 to 4.7

- lens: US7206126B2/embodiment-3
- source: US7206126B2
- example: Numerical Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.83 to 48.1
- f_number: 3.4 to 4.7
- half_field_deg: 41.05 to 24.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system, and image pick-up apparatus
using the same". It has 11 elements and one aspheric surface. The focal length is 24.83 to 48.1 mm
at f/3.4 to 4.7, with a half field of 41.05 to 24.2 degrees. It is a zoom lens for a single-lens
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
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d18 | d19 |
|---|---|---|---|---|---|---|
| 1 | 24.83 | 3.4 | 41.05 | 22.78 | -0.5 | 2.2 |
| 2 | 28.01 | not given | not given | 17.7 | 0.13 | 4.25 |
| 3 | 48.1 | 4.7 | 24.2 | 1.12 | 4.15 | 17.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.064 | 1.71 | 1.834 / 37.2 | element 1 |
| 2 | 16.399 | 7.75 | air |  |
| 3 | 101.626 | 1.44 | 1.71999 / 50.2 | element 2 |
| 4 | 23.54 | 0.07 | 1.52463 / 47.9 | element 3 |
| 5 | 19.934 | 4.24 | air | asphere |
| 6 | 26.556 | 3.91 | 1.80518 / 25.4 | element 4 |
| 7 | 68.961 | d7 | air |  |
| 8 | 147.799 | 2.4 | 1.6228 / 57 | element 5 |
| 9 | -72.137 | 1.9 | air |  |
| 10 | infinity | 0.7 | air | stop |
| 11 | 24.337 | 6.9 | 1.6393 / 44.9 | element 6 |
| 12 | -19.142 | 3.22 | 1.8061 / 40.9 | element 7 |
| 13 | 119.554 | 0.1 | air |  |
| 14 | 29.899 | 4.98 | 1.6968 / 55.5 | element 8 |
| 15 | -247.696 | 1.29 | 1.80518 / 25.4 | element 9 |
| 16 | 18.682 | 1.95 | air |  |
| 17 | -211.596 | 2.5 | 1.7495 / 35.3 | element 10 |
| 18 | -24.212 | d18 | air | diffractive |
| 19 | infinity | d19 | air | flare stop |
| 20 | -73.818 | 1.55 | 1.51728 / 69.6 | element 11 |
| 21 | -108.244 | 37.78 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.417717E-05 | -5.672184E-08 | 1.064934E-11 | -4.968765E-13 |

Diffractive surface:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 18 | -3.77047E-04 | -1.52834E-07 | 4.19753E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.83 | mm | 0.0993 | printed | table of Numerical Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 28.01 | mm | 0.112 | printed | table of Numerical Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 48.1 | mm | 0.192 | printed | table of Numerical Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.78 | mm | 0.06 | printed | "skinf" in the table of the embodiment in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.78 | mm | 0.06 | printed | "skinf" in the table of the embodiment in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.78 | mm | 0.06 | printed | "skinf" in the table of the embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is between two cemented glasses or at the back of a lens, as the table
  marks it. The coefficients C1, C2 and C3 of the text belong to the powers 2, 4 and 6 of the
  height. The design wavelength is the d line, order 1.
- F-number and field are printed for the two ends only.
- The table was read by an AI from the text of the patent and traced before it was taken.

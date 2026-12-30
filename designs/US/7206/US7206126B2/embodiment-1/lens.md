# Zoom lens, 17 elements, 72.12 to 290.35 mm, f/4.5 to 5.8

- lens: US7206126B2/embodiment-1
- source: US7206126B2
- example: Numerical Embodiment 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.12 to 290.35
- f_number: 4.5 to 5.8
- half_field_deg: 16.7 to 4.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system, and image pick-up apparatus
using the same". It has 17 elements and one aspheric surface. The focal length is 72.12 to 290.35 mm
at f/4.5 to 5.8, with a half field of 16.7 to 4.25 degrees. It is a zoom lens for a single-lens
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
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.12 | 4.5 | 16.7 | 2.74 | 9.43 | 3.79 | 12.89 | 17.29 | 3 |
| 2 | 128.05 | not given | not given | 32.81 | 6.27 | 7.83 | 7.86 | 14.33 | 9.12 |
| 3 | 290.35 | 5.8 | 4.25 | 62.24 | 1.92 | 13.82 | 1.86 | 1.82 | 25.99 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.908 | 5.86 | 1.51633 / 64.1 | element 1 |
| 2 | 280.031 | 0.15 | air |  |
| 3 | 64.797 | 1.96 | 1.834 / 37.2 | element 2 |
| 4 | 36.828 | 8.18 | 1.48749 / 70.2 | element 3, diffractive |
| 5 | 192.388 | d5 | air |  |
| 6 | 93.113 | 0.98 | 1.713 / 53.9 | element 4 |
| 7 | 27.855 | 3.14 | air |  |
| 8 | -32.081 | 0.98 | 1.62299 / 58.2 | element 5 |
| 9 | 37.125 | 2.75 | 1.84666 / 23.9 | element 6 |
| 10 | 365.564 | d10 | air |  |
| 11 | 51.834 | 4.01 | 1.51633 / 54.1 | element 7 |
| 12 | -36.07 | 1.4 | 1.85026 / 32.3 | element 8 |
| 13 | -50.761 | 0.15 | air |  |
| 14 | 42.383 | 2.35 | 1.48749 / 70.2 | element 9 |
| 15 | 107.629 | 2.45 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -26.272 | 1.47 | 1.62041 / 60.3 | element 10 |
| 18 | -79.945 | d18 | air |  |
| 19 | 685.992 | 3.03 | 1.48749 / 70.2 | element 11 |
| 20 | -41.776 | 0.11 | air |  |
| 21 | 153.703 | 1.12 | 1.84666 / 23.9 | element 12 |
| 22 | 40.347 | 0.74 | air |  |
| 23 | 65.831 | 3.79 | 1.48749 / 70.2 | element 13 |
| 24 | -54.646 | 0.11 | air |  |
| 25 | 37.622 | 3.67 | 1.61117 / 55.9 | element 14 |
| 26 | -274.612 | d26 | air |  |
| 27 | -168.885 | 0.95 | 1.863 / 41.5 | element 15 |
| 28 | 54.718 | 0.63 | air |  |
| 29 | 79.309 | 4.33 | 1.74077 / 27.8 | element 16 |
| 30 | -32.04 | 0.7 | air |  |
| 31 | -30.59 | 0.95 | 1.788 / 47.4 | element 17 |
| 32 | 59.229 | d32 | air | asphere |
| 33 | infinity | 38.88 | air | flare stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 32 | 0 | -4.073724E-07 | 1.007712E-09 | -1.454069E-11 |

Diffractive surface:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 4 | -3.79247E-05 | -4.46511E-09 | -1.20977E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.12 | mm | 0.288 | printed | table of Numerical Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 128.05 | mm | 0.512 | printed | table of Numerical Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 290.35 | mm | 1.16 | printed | table of Numerical Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.88 | mm | 0.25 | printed | "skinf" in the table of the embodiment in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.88 | mm | 0.25 | printed | "skinf" in the table of the embodiment in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.88 | mm | 0.25 | printed | "skinf" in the table of the embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is between two cemented glasses or at the back of a lens, as the table
  marks it. The coefficients C1, C2 and C3 of the text belong to the powers 2, 4 and 6 of the
  height. The design wavelength is the d line, order 1.
- F-number and field are printed for the two ends only.
- With this table the focal length at the wide end is 0.4 % longer than printed and the image lies
  up to 0.17 mm from the printed place; the other two positions agree within 0.12 %. So a small
  misprint may be left in the text.
- The text prints n12 as 1.34666; with the Abbe number 23.9 it is 1.84666. The Abbe number of glass
  7, 54.1, is probably 64.1 as for the same glass in surface 1. It is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

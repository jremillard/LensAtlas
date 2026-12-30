# Zoom lens, 5 elements, 39 to 78 mm, f/4.1 to 8.2

- lens: US5663837A/lens-table-4
- source: US5663837A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 78
- f_number: 4.1 to 8.2
- half_field_deg: 28.9 to 15.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Lens system". It has 5 elements and 3 aspheric
surfaces. The focal length is 39 to 78 mm at f/4.1 to 8.2, with a half field of 28.9 to 15.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39 | 4.1 | 28.9 | 11.77 | 12.12552 |
| 2 | 50 | 5.3 | 23.1 | 7.48 | 23.43579 |
| 3 | 78 | 8.2 | 15.5 | 2.01 | 52.27528 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 400 | 1.5 | 1.6727 / 32.2 | element 1 |
| 2 | 31.549 | 0.3 | air |  |
| 3 | 19.64 | 3.3 | 1.58518 / 30.2 | element 2, asphere |
| 4 | 17.037 | 2.3 | air | asphere |
| 5 | 59.105 | 3.4 | 1.5186 / 70 | element 3 |
| 6 | -10.847 | 2.2 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -39.761 | 2.3 | 1.58518 / 30.2 | element 4, asphere |
| 9 | -20.501 | 4.25 | air |  |
| 10 | -11.178 | 1.5 | 1.717 / 48 | element 5 |
| 11 | -62.82 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.5966 | -3.019E-04 | -4.545E-06 | -4.977E-10 | -1.86E-10 |
| 4 | -0.7843 | -1.532E-04 | -3.449E-06 | 4.114E-08 | 3.417E-11 |
| 8 | -0.7009 | 3.928E-05 | 3.371E-07 | -2.399E-09 | 2.805E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints .kappa. = 1 + K. The table has K.
- The patent text prints C_8 of the 4th surface as -0.4114 x 10^-7. With the plus sign, as on the
  same surface of Embodiments 5 and 6 (0.2809 and 0.4413 x 10^-7), the rays meet within 0.2 mm; with
  the minus sign they miss by 7 to 25 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

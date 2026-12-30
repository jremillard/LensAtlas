# Projection lens, 10 elements, 9.166 mm, f/1.5

- lens: US9690082B2/embodiment-2
- source: US9690082B2
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.166
- f_number: 1.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Sintai Optical and Asia Optical from the patent "Wide-angle projection lens".
It has 10 elements with 4 aspheric surfaces. The focal length is 9.166 mm at f/1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 8.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.55154 | 3.88 | 1.525 / 56.4 | asphere |
| 2 | 12.59388 | 13.377 | air | asphere |
| 3 | -27.02 | 1.5 | 1.8061 / 40.9 |  |
| 4 | 27.02 | 9.02 | air |  |
| 5 | 1000 | 8 | 1.8061 / 40.9 |  |
| 6 | -35.3563 | 0.1 | air |  |
| 7 | 29.89426 | 5.73 | 1.788 / 47.4 |  |
| 8 | 1000 | 15.769 | air |  |
| 9 | infinity | 6.708 | air | stop |
| 10 | -85.2672 | 3.02 | 1.497 / 81.5 |  |
| 11 | -11.5916 | 0.6 | 1.72825 / 28.5 |  |
| 12 | 33.58355 | 0.1 | air |  |
| 13 | 20.18161 | 0.8 | 1.834 / 37.2 |  |
| 14 | 13.94329 | 4.51 | 1.497 / 81.5 |  |
| 15 | -63.4386 | 1.05 | air |  |
| 16 | 96.72 | 2.05 | 1.84666 / 23.8 |  |
| 17 | -93.72 | 0.126 | air |  |
| 18 | 30.9841 | 6.96 | 1.51633 / 64.0 | asphere |
| 19 | -20.4768 | 4.87 | air | asphere |
| 20 | infinity | 14 | 1.51633 / 64.0 | plane plate |
| 21 | infinity | 0.65 | 1.48749 / 70.2 | plane plate |
| 22 | infinity | 2.98 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 5.01187 | -3.01E-07 | -1.98E-09 | 9.26E-12 | -1.69E-14 |
| 2 | -0.70861 | -1.09E-05 | -1.07E-08 | 2.61E-10 | 3.31E-13 |
| 18 | 0 | -3.73E-05 | 1.84E-08 | 9.67E-10 | 1.53E-12 |
| 19 | -1.00729 | 6.19E-06 | 9.24E-08 | -4.64E-10 | -5.21E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.166 | mm | 0.0917 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced, the picture is blurred off the axis, to about 0.04 mm at 30 degrees and 0.17 mm at the
  edge of the field, more than the curves the text describes would allow. The aspheric table
  probably has a misprint. No single digit or sign cures it, so the table is kept as printed.
- The patent prints most indices with two or three decimals only. The Abbe numbers name the glasses,
  so the five-digit indices of these glasses are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.

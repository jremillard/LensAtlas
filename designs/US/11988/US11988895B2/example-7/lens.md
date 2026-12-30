# Viewfinder eyepiece, 4 elements, 16.7 mm

- lens: US11988895B2/example-7
- source: US11988895B2
- example: Numerical example 7, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 16.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by CANON KABUSHIKI KAISHA from the patent "Observation optical system and
apparatus having the same". It has 4 elements and five aspheric surfaces. The focal length is 16.7
mm. It shows the small display of an electronic viewfinder to the eye, 23 mm behind the last glass.
The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 15.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: object heights up to 3.217.
- Image plane: none, the light leaves parallel.

| position | setting (dioptres) | focal length | d4 | d12 |
|---|---|---|---|---|
| 1 | 0 | 16.7 | 2.6 | 2.61 |
| 2 | -1 | 16.7 | 2.36 | 3.01 |
| 3 | -5 | 16.7 | 1.07 | 4.29 |
| 4 | 2 | 16.7 | 3.46 | 1.44 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.1 | cover glass of the display |
| 2 | infinity | 2.4 | air |  |
| 3 | infinity | 8 | 1.834 / 37.2 | prism, unfolded |
| 4 | infinity | d4 | air |  |
| 5 | 26.56 | 9.25 | 1.85135 / 40.1 | element 1 |
| 6 | -11.463 | 2.78 | air | asphere |
| 7 | -5.419 | 1.48 | 1.651 / 21.5 | element 2, asphere |
| 8 | -559.787 | 0.3 | air | asphere |
| 9 | 64.096 | 4.96 | 1.85135 / 40.1 | element 3 |
| 10 | -16.116 | 0.38 | air | asphere |
| 11 | -330.547 | 1.5 | 1.85135 / 40.1 | element 4, asphere |
| 12 | -87.784 | d12 | air |  |
| 13 | infinity | 1 | 1.49171 / 57.4 | cover glass |
| 14 | infinity | 23 | air |  |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.896739 | 1.40579E-04 | -1.40304E-07 | -1.20332E-09 | 4.37568E-12 |
| 7 | -1.72726 | 2.86825E-04 | -2.54542E-06 | 1.07202E-08 | -1.64392E-11 |
| 8 | -20.0703 | 7.06128E-05 | -2.04709E-07 | 1.03566E-10 | 7.04374E-13 |
| 10 | -4.88826 | 1.02869E-04 | -1.00942E-06 | 3.92627E-09 | -3.22191E-12 |
| 11 | 0 | 1.40836E-09 | -1.47238E-07 | 8.72409E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.7 | mm | 0.06 | printed | numerical example 7 in text.md |
| f_2 | focal length | position 2 | 16.7 | mm | 0.06 | printed | numerical example 7 in text.md |
| f_3 | focal length | position 3 | 16.7 | mm | 0.06 | printed | numerical example 7 in text.md |
| f_4 | focal length | position 4 | 16.7 | mm | 0.06 | printed | numerical example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light runs from the display, which touches surface 1, to the eye. At the setting 0 it leaves
  parallel. The four settings give -0.2, -1.0, -5.6, 2.9 dioptres when calculated from the table.
  The outer two are ends of the range and not exact.
- Rays traced backward from a pupil of 4 mm meet on the display within 8.8 micrometers up to its
  corner, and reach 3.215 mm there; half of the printed diagonal is 3.217 mm.
- Field: half of the printed diagonal of the display. The printed pupil diameter is 10 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

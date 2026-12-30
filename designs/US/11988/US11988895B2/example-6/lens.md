# Viewfinder eyepiece, 3 elements, 18.7 mm

- lens: US11988895B2/example-6
- source: US11988895B2
- example: Numerical example 6, in text.md
- type: viewfinder eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 18.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by CANON KABUSHIKI KAISHA from the patent "Observation optical system and
apparatus having the same". It has 3 elements and four aspheric surfaces. The focal length is 18.7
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
- Stop: surface 13.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: object heights up to 3.217.
- Image plane: none, the light leaves parallel.

| position | setting (dioptres) | focal length | d4 | d10 |
|---|---|---|---|---|
| 1 | 0 | 18.7 | 2.72 | 1.45 |
| 2 | -1 | 18.7 | 2.37 | 1.8 |
| 3 | -5 | 18.7 | 1.07 | 3.09 |
| 4 | 2 | 18.7 | 3.55 | 0.62 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.1 | cover glass of the display |
| 2 | infinity | 2.4 | air |  |
| 3 | infinity | 7.5 | 1.834 / 37.2 | prism, unfolded |
| 4 | infinity | d4 | air |  |
| 5 | 57.475 | 4.45 | 1.76802 / 49.2 | element 1 |
| 6 | -14.399 | 3.52 | air | asphere |
| 7 | -5.527 | 2.2 | 1.6355 / 23.9 | element 2, asphere |
| 8 | -16.114 | 0.15 | air | asphere |
| 9 | 189.354 | 6 | 1.76802 / 49.2 | element 3 |
| 10 | -13.731 | d10 | air | asphere |
| 11 | infinity | 1 | 1.49171 / 57.4 | cover glass |
| 12 | infinity | 23 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.690825 | 8.38523E-05 | -6.11664E-07 | 7.67392E-09 | -4.11453E-11 |
| 7 | -1.90508 | 3.96382E-05 | -1.65188E-06 | -8.19135E-09 | 9.04048E-11 |
| 8 | -7.66349 | 2.88263E-04 | -3.08349E-06 | 1.31547E-08 | -1.74846E-11 |
| 10 | -1.83793 | -1.51567E-05 | -4.27702E-07 | 4.0227E-09 | -1.15184E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.7 | mm | 0.06 | printed | numerical example 6 in text.md |
| f_2 | focal length | position 2 | 18.7 | mm | 0.06 | printed | numerical example 6 in text.md |
| f_3 | focal length | position 3 | 18.7 | mm | 0.06 | printed | numerical example 6 in text.md |
| f_4 | focal length | position 4 | 18.7 | mm | 0.06 | printed | numerical example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light runs from the display, which touches surface 1, to the eye. At the setting 0 it leaves
  parallel. The four settings give 0.0, -1.0, -4.7, 2.4 dioptres when calculated from the table. The
  outer two are ends of the range and not exact.
- Rays traced backward from a pupil of 4 mm meet on the display within 4.6 micrometers up to its
  corner, and reach 3.218 mm there; half of the printed diagonal is 3.217 mm.
- Field: half of the printed diagonal of the display. The printed pupil diameter is 10 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

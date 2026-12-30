# Viewfinder eyepiece, 3 elements, 17.3 mm

- lens: US11988895B2/example-5
- source: US11988895B2
- example: Numerical example 5, in text.md
- type: viewfinder eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 17.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by CANON KABUSHIKI KAISHA from the patent "Observation optical system and
apparatus having the same". It has 3 elements and four aspheric surfaces. The focal length is 17.3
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
| 1 | 0 | 17.3 | 2.68 | 2.61 |
| 2 | -1 | 17.3 | 2.43 | 3.01 |
| 3 | -5 | 17.3 | 1.07 | 4.29 |
| 4 | 2 | 17.3 | 3.61 | 1.44 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.1 | cover glass of the display |
| 2 | infinity | 1.4 | air |  |
| 3 | infinity | 7.5 | 1.834 / 37.2 | prism, unfolded |
| 4 | infinity | d4 | air |  |
| 5 | 38.725 | 6.19 | 1.76802 / 49.2 | element 1 |
| 6 | -12.483 | 3.78 | air | asphere |
| 7 | -6.314 | 1.47 | 1.6355 / 23.9 | element 2, asphere |
| 8 | -36.874 | 0.2 | air | asphere |
| 9 | 142.426 | 6.67 | 1.76802 / 49.2 | element 3 |
| 10 | -12.969 | d10 | air | asphere |
| 11 | infinity | 1 | 1.49171 / 57.4 | cover glass |
| 12 | infinity | 23 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.629498 | 1.19468E-04 | -4.49758E-07 | 8.06285E-10 | 4.56492E-12 |
| 7 | -1.4734 | 1.85691E-04 | -3.51354E-06 | 1.54064E-08 | -3.68192E-12 |
| 8 | -9.42027 | 1.27913E-04 | -9.2144E-07 | -2.65348E-10 | 7.48724E-12 |
| 10 | -1.26617 | 6.28629E-05 | -9.49756E-07 | 6.89539E-09 | -1.46285E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.3 | mm | 0.06 | printed | numerical example 5 in text.md |
| f_2 | focal length | position 2 | 17.3 | mm | 0.06 | printed | numerical example 5 in text.md |
| f_3 | focal length | position 3 | 17.3 | mm | 0.06 | printed | numerical example 5 in text.md |
| f_4 | focal length | position 4 | 17.3 | mm | 0.06 | printed | numerical example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light runs from the display, which touches surface 1, to the eye. At the setting 0 it leaves
  parallel. The four settings give -0.2, -1.1, -5.6, 2.9 dioptres when calculated from the table.
  The outer two are ends of the range and not exact.
- Rays traced backward from a pupil of 4 mm meet on the display within 6.9 micrometers up to its
  corner, and reach 3.224 mm there; half of the printed diagonal is 3.217 mm.
- Field: half of the printed diagonal of the display. The printed pupil diameter is 10 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

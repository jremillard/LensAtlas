# Viewfinder eyepiece, 4 elements, 19.6 mm

- lens: US11988895B2/example-8
- source: US11988895B2
- example: Numerical example 8, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 19.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by CANON KABUSHIKI KAISHA from the patent "Observation optical system and
apparatus having the same". It has 4 elements and five aspheric surfaces. The focal length is 19.6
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
| 1 | 0 | 19.6 | 2.76 | 2.61 |
| 2 | -1 | 19.6 | 2.39 | 3.01 |
| 3 | -5 | 19.6 | 1.07 | 4.29 |
| 4 | 2 | 19.6 | 3.88 | 1.44 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.1 | cover glass of the display |
| 2 | infinity | 2 | air |  |
| 3 | infinity | 15 | 1.834 / 37.2 | prism, unfolded |
| 4 | infinity | d4 | air |  |
| 5 | 26.96 | 6.81 | 1.88202 / 37.2 | element 1 |
| 6 | -20.302 | 4.41 | air | asphere |
| 7 | -6.551 | 1.5 | 1.651 / 21.5 | element 2, asphere |
| 8 | -49.76 | 0.3 | air | asphere |
| 9 | 31.26 | 4.87 | 1.531 / 56 | element 3 |
| 10 | -13.846 | 0.4 | air | asphere |
| 11 | -316.353 | 1.5 | 1.531 / 56 | element 4, asphere |
| 12 | -60.253 | d12 | air |  |
| 13 | infinity | 1 | 1.49171 / 57.4 | cover glass |
| 14 | infinity | 23 | air |  |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.330456 | 6.13001E-05 | -7.08532E-08 | -8.15267E-10 | 5.59645E-12 |
| 7 | -1.31789 | 3.64324E-04 | -3.1979E-06 | 1.52536E-08 | -2.50693E-11 |
| 8 | 7.74508 | 8.92913E-05 | -5.6919E-07 | -4.2962E-10 | 1.40568E-11 |
| 10 | -4.27201 | 1.60683E-04 | -8.25502E-07 | 4.85238E-09 | -2.0505E-11 |
| 11 | 0 | 1.26889E-10 | -3.88095E-08 | -1.5025E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.6 | mm | 0.06 | printed | numerical example 8 in text.md |
| f_2 | focal length | position 2 | 19.6 | mm | 0.06 | printed | numerical example 8 in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.06 | printed | numerical example 8 in text.md |
| f_4 | focal length | position 4 | 19.6 | mm | 0.06 | printed | numerical example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light runs from the display, which touches surface 1, to the eye. At the setting 0 it leaves
  parallel. The four settings give -0.1, -1.0, -4.5, 2.9 dioptres when calculated from the table.
  The outer two are ends of the range and not exact.
- Rays traced backward from a pupil of 4 mm meet on the display within 6.4 micrometers up to its
  corner, and reach 3.222 mm there; half of the printed diagonal is 3.217 mm.
- Field: half of the printed diagonal of the display. The printed pupil diameter is 10 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

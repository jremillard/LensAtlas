# Viewfinder eyepiece, 3 elements, 18.7 mm

- lens: US11988895B2/example-1
- source: US11988895B2
- example: Numerical example 1, in text.md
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
| 1 | 0 | 18.7 | 2.55 | 1.3 |
| 2 | -1 | 18.7 | 2.19 | 1.65 |
| 3 | -5 | 18.7 | 1.07 | 2.78 |
| 4 | 2 | 18.7 | 3.23 | 0.62 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.1 | cover glass of the display |
| 2 | infinity | 2.4 | air |  |
| 3 | infinity | 7.5 | 1.834 / 37.2 | prism, unfolded |
| 4 | infinity | d4 | air |  |
| 5 | 45.231 | 4.65 | 1.76802 / 49.2 | element 1 |
| 6 | -15.489 | 3.49 | air | asphere |
| 7 | -4.014 | 1.2 | 1.6355 / 23.9 | element 2, asphere |
| 8 | -7.629 | 0.55 | air | asphere |
| 9 | 151.752 | 6.87 | 1.76802 / 49.2 | element 3 |
| 10 | -14.49 | d10 | air | asphere |
| 11 | infinity | 1 | 1.49171 / 57.4 | cover glass |
| 12 | infinity | 23 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.666748 | -2.85417E-05 | 1.39887E-06 | -1.10652E-08 | 2.81105E-11 |
| 7 | -2.18343 | 1.54046E-04 | -1.65834E-06 | -4.30312E-08 | 3.85331E-10 |
| 8 | -5.65588 | 7.37605E-04 | -1.02719E-05 | 6.14376E-08 | -1.34191E-10 |
| 10 | -0.764153 | 3.04449E-05 | -4.75055E-07 | 4.20704E-09 | -1.22627E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.7 | mm | 0.06 | printed | numerical example 1 in text.md |
| f_2 | focal length | position 2 | 18.7 | mm | 0.06 | printed | numerical example 1 in text.md |
| f_3 | focal length | position 3 | 18.7 | mm | 0.06 | printed | numerical example 1 in text.md |
| f_4 | focal length | position 4 | 18.7 | mm | 0.06 | printed | numerical example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light runs from the display, which touches surface 1, to the eye. At the setting 0 it leaves
  parallel. The four settings give 0.0, -1.0, -4.2, 1.9 dioptres when calculated from the table. The
  outer two are ends of the range and not exact.
- Rays traced backward from a pupil of 4 mm meet on the display within 6 micrometers up to its
  corner, and reach 3.214 mm there; half of the printed diagonal is 3.217 mm.
- Field: half of the printed diagonal of the display. The printed pupil diameter is 10 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

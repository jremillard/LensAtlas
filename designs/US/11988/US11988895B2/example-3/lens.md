# Viewfinder eyepiece, 3 elements, 20.9 mm

- lens: US11988895B2/example-3
- source: US11988895B2
- example: Numerical example 3, in text.md
- type: viewfinder eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 20.9
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by CANON KABUSHIKI KAISHA from the patent "Observation optical system and
apparatus having the same". It has 3 elements and four aspheric surfaces. The focal length is 20.9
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
| 1 | 0 | 20.9 | 2.8 | 2.61 |
| 2 | -1 | 20.9 | 2.44 | 3.01 |
| 3 | -5 | 20.9 | 1.07 | 4.29 |
| 4 | 2 | 20.9 | 3.97 | 1.44 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.1 | cover glass of the display |
| 2 | infinity | 2.4 | air |  |
| 3 | infinity | 11 | 1.51633 / 64.1 | prism, unfolded |
| 4 | infinity | d4 | air |  |
| 5 | 70.05 | 5 | 1.535 / 55.7 | element 1 |
| 6 | -10.453 | 2.24 | air | asphere |
| 7 | -8.09 | 1.47 | 1.6355 / 23.9 | element 2, asphere |
| 8 | -30.489 | 0.2 | air | asphere |
| 9 | 565.772 | 5.3 | 1.535 / 55.7 | element 3 |
| 10 | -11.482 | d10 | air | asphere |
| 11 | infinity | 1 | 1.49171 / 57.4 | cover glass |
| 12 | infinity | 23 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1.14236 | 7.8821E-05 | -6.98908E-07 | 6.72781E-09 | 3.25984E-11 |
| 7 | -0.773767 | -1.65804E-04 | 3.40985E-06 | -5.33102E-08 | 4.56325E-10 |
| 8 | 1.10047 | -1.61563E-04 | 1.59586E-06 | -2.23675E-08 | 1.59401E-10 |
| 10 | -0.564372 | 2.41444E-05 | 9.78734E-07 | -3.91803E-09 | -1.07217E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.9 | mm | 0.06 | printed | numerical example 3 in text.md |
| f_2 | focal length | position 2 | 20.9 | mm | 0.06 | printed | numerical example 3 in text.md |
| f_3 | focal length | position 3 | 20.9 | mm | 0.06 | printed | numerical example 3 in text.md |
| f_4 | focal length | position 4 | 20.9 | mm | 0.06 | printed | numerical example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light runs from the display, which touches surface 1, to the eye. At the setting 0 it leaves
  parallel. The four settings give -0.2, -1.0, -4.2, 2.5 dioptres when calculated from the table.
  The outer two are ends of the range and not exact.
- Rays traced backward from a pupil of 4 mm meet on the display within 11 micrometers up to its
  corner, and reach 3.229 mm there; half of the printed diagonal is 3.217 mm.
- Field: half of the printed diagonal of the display. The printed pupil diameter is 10 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

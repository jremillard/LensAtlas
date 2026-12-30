# Viewfinder eyepiece, 3 elements, 17.3 mm

- lens: US11988895B2/example-2
- source: US11988895B2
- example: Numerical example 2, in text.md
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
| 2 | infinity | 2 | air |  |
| 3 | infinity | 8.5 | 1.834 / 37.2 | prism, unfolded |
| 4 | infinity | d4 | air |  |
| 5 | 32.488 | 6.22 | 1.85135 / 40.1 | element 1 |
| 6 | -14.808 | 3.68 | air | asphere |
| 7 | -6.818 | 1.42 | 1.651 / 21.5 | element 2, asphere |
| 8 | -112.547 | 0.15 | air | asphere |
| 9 | 131.272 | 6.37 | 1.85135 / 40.1 | element 3 |
| 10 | -13.95 | d10 | air | asphere |
| 11 | infinity | 1 | 1.49171 / 57.4 | cover glass |
| 12 | infinity | 23 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.517963 | 1.31147E-04 | -9.49493E-07 | 7.11126E-09 | -2.06714E-11 |
| 7 | -2.30355 | -4.79553E-05 | -4.1173E-07 | 4.18329E-09 | -9.10282E-12 |
| 8 | -229.196 | 9.77074E-05 | -6.23395E-07 | -5.31801E-11 | 6.3022E-12 |
| 10 | -2.73927 | -4.98063E-06 | -4.94289E-07 | 4.6985E-09 | -1.20091E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.3 | mm | 0.06 | printed | numerical example 2 in text.md |
| f_2 | focal length | position 2 | 17.3 | mm | 0.06 | printed | numerical example 2 in text.md |
| f_3 | focal length | position 3 | 17.3 | mm | 0.06 | printed | numerical example 2 in text.md |
| f_4 | focal length | position 4 | 17.3 | mm | 0.06 | printed | numerical example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light runs from the display, which touches surface 1, to the eye. At the setting 0 it leaves
  parallel. The four settings give -0.2, -1.0, -5.5, 2.9 dioptres when calculated from the table.
  The outer two are ends of the range and not exact.
- Rays traced backward from a pupil of 4 mm meet on the display within 5.1 micrometers up to its
  corner, and reach 3.23 mm there; half of the printed diagonal is 3.217 mm.
- Field: half of the printed diagonal of the display. The printed pupil diameter is 10 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

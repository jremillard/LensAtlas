# Lens for visible and infrared light, 5 elements, 5.06 mm, f/1.8

- lens: US10809493B2/table-1
- source: US10809493B2
- example: Tables 1 and 2 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.06
- f_number: 1.8
- half_field_deg: 53
- wavelength_um: 0.5876
- reading: AI

## Description

A fixed lens for surveillance cameras by Rays Optics that keeps its focus from visible to infrared
light, with five lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.323 | 2.905 | 1.775 / 47.633 | asphere |
| 2 | 2.01 | 4.415 | air | asphere |
| 3 | 8.905 | 4.328 | 1.814 / 40.290 | asphere |
| 4 | -10.547 | 0.961 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 7.473 | 1.735 | 1.500 / 81.607 |  |
| 7 | -5.415 | 0.178 | air |  |
| 8 | -5.589 | 0.6 | 1.968 / 17.984 |  |
| 9 | -24.67 | 2.944 | air |  |
| 10 | 6.058 | 1.537 | 1.892 / 40.764 |  |
| 11 | 10.063 | 2.296 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.74 | -2.233E-03 | -1.216E-04 | 2.454E-06 | 2.981E-07 | -1.416E-08 | 1.881E-10 |
| 2 | -1.24 | -9.86E-04 | -9.995E-04 | 1.776E-04 | -1.276E-05 | 4.989E-07 | -6.325E-09 |
| 3 | 1.68 | -1.842E-04 | -3.919E-05 | 6.007E-06 | -6.635E-08 | -9.174E-09 | 0 |
| 4 | 0 | 4.887E-04 | -4.924E-05 | 1.405E-05 | -4.672E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.06 | mm | 0.0202 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

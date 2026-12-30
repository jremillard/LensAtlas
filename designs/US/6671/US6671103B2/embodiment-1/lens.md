# Zoom lens, 8 elements, 6.7 to 19.1 mm, f/2.88 to 5

- lens: US6671103B2/embodiment-1
- source: US6671103B2
- example: embodiment 1 of the patent
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 19.1
- f_number: 2.88 to 5
- half_field_deg: 34.2 to 13.4
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: AI

## Description

A 2.8x zoom lens for digital cameras by Canon, from the patent "Zoom lens and optical apparatus
using the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table. The fields are 0, 0.7 and 1 times it, in y.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 18, plane.

| position | entrance pupil diameter | half field (deg) | d4 | d5 | d6 | d9 | d10 | d11 | d12 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2.326389 | 34.2 | 17.15 | 0.8 | 2.24 | 1.2 | 3.05 | 0.6 | 1.8 | 3.44 | 4.355 |
| 2 | 3.34026 | 19 | 5.3 | 0.8 | 2.24 | 1.2 | 2.77 | 0.6 | 1.8 | 11.72 | 4.355 |
| 3 | 3.82 | 13.4 | 1.12 | 0.8 | 2.24 | 1.2 | 2.5 | 0.6 | 1.8 | 19.99 | 4.355 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 95.655 | 1.5 | 1.80238 / 40.8 |  |
| 2 | even asphere | 5.705 | 2.18 | air | asphere |
| 3 | sphere | 10.647 | 2.05 | 1.846659 / 23.8 |  |
| 4 | sphere | 31.989 | d4 | air |  |
| 5 | sphere | infinity | d5 | air | stop |
| 6 | even asphere | 6.035 | d6 | 1.7433 / 49.2 | asphere |
| 7 | sphere | -14.355 | 0.7 | 1.674788 / 34.4 |  |
| 8 | sphere | 5.311 | 0.68 | air |  |
| 9 | sphere | 24.734 | d9 | 1.847 / 23.8 |  |
| 10 | sphere | -6224.56 | d10 | air |  |
| 11 | sphere | 19.837 | d11 | 1.846659 / 23.8 |  |
| 12 | sphere | 9.564 | d12 | 1.48749 / 70.2 |  |
| 13 | sphere | -23.098 | d13 | air |  |
| 14 | sphere | 16 | 1.65 | 1.487 / 70.4 |  |
| 15 | sphere | -383.541 | 1.5 | air |  |
| 16 | sphere | infinity | 3.1 | 1.51633 / 64.2 |  |
| 17 | sphere | infinity | d17 | air | to the image |
| 18 | sphere | infinity |  |  | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.3 | 3.91358E-04 | 2.47171E-07 | -3.57102E-08 | 4.67101E-10 |
| 6 | 0.00685202 | -2.8348E-04 | 3.56671E-06 | -1.2228E-06 | 4.61961E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7 | mm | 0.051 | printed | embodiment 1 |
| f_2 | focal length | position 2 | 12.86 | mm | 0.0514 | printed | embodiment 1 |
| f_3 | focal length | position 3 | 19.1 | mm | 0.0764 | printed | embodiment 1 |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- Misprint corrected: surface 2, K. The table gives 1.3, and this file uses -1.3 (another sign). Of
  all changes of one number it makes the picture sharpest: the blur on the axis is about 21 times
  smaller, and over the field about 42 times.
- The patent does not print the distance to the image. It is set to the focus of
  position 1. The focus of position 3 is 0.017 farther back.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- The text of the patent gives no F-number and no field for position 2. The values 3.85 and 19 degrees
  are not from its tables. No expected value depends on them.
- A second AI compared the numbers with the source and corrected: number of elements
  (8, the plane glass block had been counted as a lens). The table and the other numbers agree.

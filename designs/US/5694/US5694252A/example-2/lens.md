# Video zoom lens, 11 elements, 3.53 to 66.91 mm, f/1.64

- lens: US5694252A/example-2
- source: US5694252A
- example: Example 2 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 3.5318 to 65.109
- f_number: 1.64 to 2.15
- half_field_deg: 35.555 to 1.82
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 11 elements and 1
aspheric surface. The focal length is 3.5318 to 65.109 mm at f/1.64 to 2.15, with a half field of
35.555 to 1.82 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: at the calculated distance, the last thickness.

| position | object distance | F-number | half field (deg) | d5 | d10 | d15 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2000 | 1.64 | 35.555 | 0.53 | 23.27 | 7.13 | 0.9 | 5.249 |
| 2 | 2000 | 2.15 | 1.82 | 22.43 | 1.37 | 4.92 | 3.12 | 5.249 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.192 | 0.95 | 1.93603 / 18.5 | element 1 |
| 2 | 29.137 | 5.32 | 1.72258 / 51.4 | element 2 |
| 3 | -590.325 | 0.11 | air |  |
| 4 | 28.051 | 3.4 | 1.81803 / 43 | element 3 |
| 5 | 71.739 | d5 | air |  |
| 6 | 93.501 | 0.66 | 1.82161 / 44.4 | element 4 |
| 7 | 7.791 | 2.89 | air |  |
| 8 | -10.585 | 0.64 | 1.76494 / 45.3 | element 5 |
| 9 | 6.33 | 2.88 | 1.82037 / 26.3 | element 6 |
| 10 | 120.325 | d10 | air |  |
| 11 | infinity | 1.38 | air | stop |
| 12 | 22.6778 | 2.76 | 1.61044 / 60.6 | element 7, asphere |
| 13 | -12.447 | 0.41 | air |  |
| 14 | -12.089 | 0.95 | 1.86765 / 22.5 | element 8 |
| 15 | -17.934 | d15 | air |  |
| 16 | 18.955 | 2.38 | 1.58865 / 62 | element 9 |
| 17 | -30.836 | d17 | air |  |
| 18 | 16.815 | 0.85 | 1.81297 / 25.5 | element 10 |
| 19 | 6.828 | 0.64 | air |  |
| 20 | 12.861 | 2.08 | 1.47206 / 60.2 | element 11 |
| 21 | -12.861 | 1 | air |  |
| 22 | infinity | 3.7 | 1.51633 / 64 | plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -4.4416153 | -1.038364E-04 | -2.256424E-07 | 3.901273E-09 | 1.918931E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length_wide | focal length | position 1 | 3.53 | mm | 0.03 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say so, but the table is for an object 2.0 m in front of surface 1: only then
  the image stays at the same place, within 0.01 mm, at both ends of the zoom range. For an object
  at infinity it would move by 1.8 mm or more.
- The printed focal lengths 3.53 and 66.91 mm are for an object at infinity, where group 4 stands
  elsewhere at the long end. With the spaces of the table the focal lengths are 3.53 and 65.11 mm.
- The K of the patent is 1 + K: with K = K(printed) - 1 the light on the axis is sharp.
- The two surfaces 22 and 23 are the filter and cover glass of the camera.
- The image distance is not printed. It is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.

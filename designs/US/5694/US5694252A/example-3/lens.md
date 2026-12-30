# Video zoom lens, 11 elements, 3.52 to 70.44 mm, f/1.68

- lens: US5694252A/example-3
- source: US5694252A
- example: Example 3 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 3.5335 to 68.118
- f_number: 1.68 to 2.24
- half_field_deg: 35.575 to 1.73
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 11 elements and 1
aspheric surface. The focal length is 3.5335 to 68.118 mm at f/1.68 to 2.24, with a half field of
35.575 to 1.73 degrees. The table gives 2 positions.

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
| 1 | 2000 | 1.68 | 35.575 | 0.53 | 23.9 | 7.39 | 1.02 | 5.202 |
| 2 | 2000 | 2.24 | 1.73 | 23.06 | 1.37 | 5.04 | 3.37 | 5.202 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.147 | 0.95 | 1.94212 / 18.1 | element 1 |
| 2 | 29.838 | 5.26 | 1.72682 / 51.2 | element 2 |
| 3 | -542.937 | 0.11 | air |  |
| 4 | 28.194 | 3.28 | 1.79766 / 45 | element 3 |
| 5 | 65.208 | d5 | air |  |
| 6 | 82.704 | 0.66 | 1.82849 / 43.7 | element 4 |
| 7 | 7.895 | 2.88 | air |  |
| 8 | -10.533 | 0.64 | 1.77483 / 44.1 | element 5 |
| 9 | 6.342 | 2.89 | 1.82684 / 26.4 | element 6 |
| 10 | 128.31 | d10 | air |  |
| 11 | infinity | 1.38 | air | stop |
| 12 | 22.7988 | 2.76 | 1.59981 / 61 | element 7, asphere |
| 13 | -12.402 | 0.41 | air |  |
| 14 | -12.172 | 0.95 | 1.86152 / 22.8 | element 8 |
| 15 | -17.694 | d15 | air |  |
| 16 | 18.941 | 2.37 | 1.57874 / 62.4 | element 9 |
| 17 | -31.121 | d17 | air |  |
| 18 | 16.706 | 0.85 | 1.82686 / 24.9 | element 10 |
| 19 | 6.837 | 0.64 | air |  |
| 20 | 12.8 | 2.04 | 1.46942 / 60.7 | element 11 |
| 21 | -12.8 | 1 | air |  |
| 22 | infinity | 3.7 | 1.51633 / 64 | plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -4.4401966 | -1.038386E-04 | -2.259916E-07 | 3.901238E-09 | 1.918904E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length_wide | focal length | position 1 | 3.52 | mm | 0.03 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say so, but the table is for an object 2.0 m in front of surface 1: only then
  the image stays at the same place, within 0.01 mm, at both ends of the zoom range. For an object
  at infinity it would move by 1.8 mm or more.
- The printed focal lengths 3.52 and 70.44 mm are for an object at infinity, where group 4 stands
  elsewhere at the long end. With the spaces of the table the focal lengths are 3.53 and 68.12 mm.
- The K of the patent is 1 + K: with K = K(printed) - 1 the light on the axis is sharp.
- The two surfaces 22 and 23 are the filter and cover glass of the camera.
- The image distance is not printed. It is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Video zoom lens, 11 elements, 3.52 to 63.48 mm, f/1.63

- lens: US5694252A/example-1
- source: US5694252A
- example: Example 1 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 3.5334 to 62.12
- f_number: 1.63 to 2.08
- half_field_deg: 35.305 to 1.91
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 11 elements and 1
aspheric surface. The focal length is 3.5334 to 62.12 mm at f/1.63 to 2.08, with a half field of
35.305 to 1.91 degrees. The table gives 2 positions.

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
| 1 | 2000 | 1.63 | 35.305 | 0.53 | 22.73 | 6.88 | 1 | 5.233 |
| 2 | 2000 | 2.08 | 1.91 | 21.93 | 1.33 | 4.6 | 3.28 | 5.233 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.303 | 0.95 | 1.92516 / 19.1 | element 1 |
| 2 | 28.319 | 5.48 | 1.69807 / 52.6 | element 2 |
| 3 | -386.331 | 0.11 | air |  |
| 4 | 27.662 | 3.56 | 1.83763 / 41.1 | element 3 |
| 5 | 80.527 | d5 | air |  |
| 6 | 109.004 | 0.66 | 1.82409 / 44.3 | element 4 |
| 7 | 7.666 | 2.9 | air |  |
| 8 | -10.751 | 0.64 | 1.74966 / 47.1 | element 5 |
| 9 | 6.311 | 2.9 | 1.80786 / 26.2 | element 6 |
| 10 | 116.125 | d10 | air |  |
| 11 | infinity | 1.38 | air | stop |
| 12 | 22.4638 | 2.76 | 1.61418 / 60.4 | element 7, asphere |
| 13 | -12.497 | 0.41 | air |  |
| 14 | -12.037 | 0.95 | 1.86662 / 22.6 | element 8 |
| 15 | -18.142 | d15 | air |  |
| 16 | 18.903 | 2.39 | 1.60011 / 61.4 | element 9 |
| 17 | -30.493 | d17 | air |  |
| 18 | 17.019 | 0.85 | 1.82102 / 25.1 | element 10 |
| 19 | 6.783 | 0.64 | air |  |
| 20 | 12.903 | 2.1 | 1.484 / 57.9 | element 11 |
| 21 | -12.903 | 1 | air |  |
| 22 | infinity | 3.7 | 1.51633 / 64 | plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -4.4394296 | -1.035117E-04 | -2.24568E-07 | 3.902233E-09 | 1.93347E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length_wide | focal length | position 1 | 3.52 | mm | 0.03 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say so, but the table is for an object 2.0 m in front of surface 1: only then
  the image stays at the same place, within 0.01 mm, at both ends of the zoom range. For an object
  at infinity it would move by 1.8 mm or more.
- The printed focal lengths 3.52 and 63.48 mm are for an object at infinity, where group 4 stands
  elsewhere at the long end. With the spaces of the table the focal lengths are 3.53 and 62.12 mm.
- The K of the patent is 1 + K: with K = K(printed) - 1 the light on the axis is sharp.
- The two surfaces 22 and 23 are the filter and cover glass of the camera.
- The image distance is not printed. It is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.

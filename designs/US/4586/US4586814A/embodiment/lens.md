# Zoom lens for copying machines, 0.64 to 1.21 times

- lens: US4586814A/embodiment
- source: US4586814A
- example: Embodiment of FIG. 3, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Canon for office copiers that makes the copy smaller or larger. Two equal halves sit
mirror-wise on both sides of the stop. The outer single lenses and the inner groups move so that the
light on the drum stays equally strong at every size.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Numerical aperture at the object 0.03.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d2 | d8 | image distance |
|---|---|---|---|---|
| 1 | 422.8 | 0.9 | 8.63 | 422.8 |
| 2 | 379.63 | 1.74 | 7.87 | 466.86 |
| 3 | 477.61 | 2.3 | 7.31 | 368.64 |
| 4 | 486.29 | 2.81 | 6.8 | 359.97 |
| 5 | 513.58 | 5 | 4.61 | 332.39 |
| 6 | 523.92 | 6 | 3.62 | 322.23 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -141.56 | 3.3 | 1.49171 / 57.4 |  |
| 2 | -594.13 | d2 | air |  |
| 3 | 56.82 | 12 | 1.70154 / 41.2 |  |
| 4 | -135.18 | 1.06 | air |  |
| 5 | -124.69 | 2.7 | 1.63980 / 34.5 |  |
| 6 | 46.33 | 3.18 | air |  |
| 7 | 108.79 | 5.5 | 1.72 / 43.7 |  |
| 8 | 652.03 | d8 | air |  |
| 9 | infinity | d8 | air | stop |
| 10 | -652.03 | 5.5 | 1.72 / 43.7 |  |
| 11 | -108.79 | 3.18 | air |  |
| 12 | -46.33 | 2.7 | 1.63980 / 34.5 |  |
| 13 | 124.69 | 1.06 | air |  |
| 14 | 135.18 | 12 | 1.70154 / 41.2 |  |
| 15 | -56.82 | d2 | air |  |
| 16 | 594.13 | 3.3 | 1.49171 / 57.4 |  |
| 17 | 141.56 | image distance | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 227.632 | mm | 0.7 | printed | table |
| magnification_1 | magnification | position 1 | -1 |  | 0.004 | printed | table |
| f_2 | focal length | position 2 | 225.376 | mm | 0.7 | printed | table |
| magnification_2 | magnification | position 2 | -1.212 |  | 0.004 | printed | table |
| f_3 | focal length | position 3 | 223.994 | mm | 0.7 | printed | table |
| magnification_3 | magnification | position 3 | -0.786 |  | 0.004 | printed | table |
| f_4 | focal length | position 4 | 222.782 | mm | 0.7 | printed | table |
| magnification_4 | magnification | position 4 | -0.756 |  | 0.004 | printed | table |
| f_5 | focal length | position 5 | 217.633 | mm | 0.7 | printed | table |
| magnification_5 | magnification | position 5 | -0.667 |  | 0.004 | printed | table |
| f_6 | focal length | position 6 | 215.311 | mm | 0.7 | printed | table |
| magnification_6 | magnification | position 6 | -0.636 |  | 0.004 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Index: the patent prints only two digits (1.49, 1.70, 1.64, 1.72). With them the focal length is
  1.3 % too long. The numbers here are those of common glasses with the same Abbe number (acrylic
  1.49171, 1.70154, 1.6398, 1.72). With them all six focal lengths fit within 0.1 %.
- Object and image distance: calculated from the printed magnification. The printed "distance L
  between surface 1 and R1" is really the distance to the principal plane, f times (1 + 1/m).
- With these distances the way from original to drum is the same at all six positions, 920.1 to
  921.2 mm. The patent prints 922.74 mm; the rest is the glass plate under the original, which is
  not in the table.
- Printed: stop diameter 33.5 mm, entrance pupil diameter 37.9 mm. The aperture here is a little
  smaller than these allow.
- The table was read by an AI from the text of the patent and traced before it was taken.

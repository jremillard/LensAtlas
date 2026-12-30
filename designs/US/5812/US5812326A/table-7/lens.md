# Projection lens, 9 elements, 65.667 to 66.73 mm

- lens: US5812326A/table-7
- source: US5812326A
- example: Table 7 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 65.667 to 66.73
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle lens". It has 9
elements and 5 aspheric surfaces. The focal length is 65.667 to 66.73 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: the last surface. It is the picture panel, behind its cover glass.

| position | focal length | object distance | d6 | d15 | d19 |
|---|---|---|---|---|---|
| 1 | 66.73 | 595.18 | 6.85 | 109.99 | 0 |
| 2 | 65.667 | 1005.8 | 7.42 | 106.75 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -530.89 | 9.5 | 1.49018 / 57.8 | element 1, asphere |
| 2 | -477.18 | 7.32 | air | asphere |
| 3 | 361.45 | 5.6 | 1.65844 / 50.9 | element 2 |
| 4 | 37.841 | 50.42 | air |  |
| 5 | 58.744 | 10.52 | 1.59551 / 39.2 | element 3 |
| 6 | -138.71 | d6 | air |  |
| 7 | -100.69 | 3.52 | 1.51742 / 52.4 | element 4 |
| 8 | -79.005 | 13.07 | air |  |
| 9 | -57.823 | 4.99 | 1.49018 / 57.8 | element 5, asphere |
| 10 | -56.2 | 1.5 | air | asphere |
| 11 | -70.555 | 5.03 | 1.80518 / 25.5 | element 6 |
| 12 | 65.998 | 21.46 | 1.51742 / 52.4 | element 7 |
| 13 | -65.998 | 0.3 | air |  |
| 14 | -312.32 | 12.79 | 1.62041 / 60.3 | element 8 |
| 15 | -66.122 | d15 | air |  |
| 16 | infinity | 2 | 1.49018 / 57.8 | element 9 |
| 17 | -74.14 | 8.8 | air | Fresnel surface, asphere |
| 18 | infinity | 2.2 | 1.51633 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.5599E-06 | -1.7712E-10 | 1.8809E-14 | 2.5646E-18 |
| 2 | 0 | 1.465E-06 | -1.9004E-10 | 1.1032E-14 | 1.1052E-18 |
| 9 | 0 | -2.7881E-08 | -2.0727E-10 | -5.6576E-14 | -2.6915E-18 |
| 10 | 0 | 3.1478E-06 | 4.3065E-10 | 8.8376E-14 | 7.0679E-18 |
| 17 | -5.62152 | 1.27868E-07 | 3.5898E-13 | -5.7762E-15 | -3.2584E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 66.73 | mm | 0.267 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the fourth embodiment.
- Surface 17 is the Fresnel lens of the patent: light meets it at its vertex plane and is bent as if
  the surface had the slope of the curve at that height. The curve is given by the radius and the
  aspheric terms.
- The object is the screen. Its distance is calculated so that the image falls on the last surface,
  where the text has the picture panel.
- Focal lengths: the patent gives them for the e line (546.1 nm), although the indices are those of
  the d line. With the indices at the e line the first lens group has 97.42 mm (printed 97.42) and
  the whole lens 66.72 mm (printed 66.73).
- The patent prints the curvature c of the aspheres also as a number; all agree with the radii.
- The magnifications are -9.8 and -16.2 (screen to panel); the text says 10 and 16.
- The table was read by an AI from the text of the patent and traced before it was taken.

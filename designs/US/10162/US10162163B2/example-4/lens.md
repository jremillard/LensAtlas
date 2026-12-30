# Imaging lens for near objects, 14 elements, 44.93 mm

- lens: US10162163B2/example-4
- source: US10162163B2
- example: Example 4, in text.md
- type: macro lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 44.93
- wavelength_um: 0.5876
- reading: AI

## Description

An imaging lens for near objects by Olympus from the patent "Image pickup apparatus and image pickup
system". It has 14 elements with 10 aspheric surfaces. The focal length is 44.93 mm. It images an
object 60.0 mm in front of it with a magnification of -0.35. The numerical aperture on the side of
the object is 0.07.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.07.
- Field: image heights up to 17.88.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5221.748 | 16.37 | 1.73077 / 40.51 |  |
| 2 | -175.401 | 1.76 | air |  |
| 3 | -233855.651 | 13.32 | 1.62041 / 60.29 |  |
| 4 | -154.905 | 60.7 | air |  |
| 5 | -28.919 | 1.71 | 1.5836 / 30.33 | asphere |
| 6 | 107.81 | 7.7 | air | asphere |
| 7 | 59.011 | 5.45 | 1.497 / 81.61 |  |
| 8 | -46.139 | 0.49 | air |  |
| 9 | -5647.022 | 4.32 | 1.84666 / 23.78 |  |
| 10 | -34.878 | 1.5 | 1.72047 / 34.71 |  |
| 11 | 57.168 | 2.71 | air |  |
| 12 | infinity | 0.37 | air | stop |
| 13 | 35.185 | 6.57 | 1.53366 / 55.96 | asphere |
| 14 | -27.032 | 0.1 | air | asphere |
| 15 | -34.971 | 1.53 | 1.72047 / 34.71 |  |
| 16 | 39.286 | 5.51 | 1.618 / 63.33 |  |
| 17 | -98.149 | 0.1 | air |  |
| 18 | 73.902 | 5.84 | 1.497 / 81.61 | asphere |
| 19 | -59.493 | 0.61 | air | asphere |
| 20 | 26.168 | 5.7 | 1.72 / 43.69 |  |
| 21 | 79.838 | 1.2 | air |  |
| 22 | 90.083 | 1.67 | 1.58313 / 59.38 |  |
| 23 | 17.384 | 11.71 | air |  |
| 24 | -473.682 | 3.37 | 1.53366 / 55.96 | asphere |
| 25 | -62.504 | 11.18 | air | asphere |
| 26 | -25.843 | 5 | 1.53366 / 55.96 | asphere |
| 27 | 99.885 | 2.51 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | plane plate |
| 29 | infinity | 0.7 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 1.28943E-05 | -1.34791E-08 | 0 |
| 6 | 0 | 2.19446E-05 | 4.90652E-09 | 0 |
| 13 | 0 | -1.04019E-05 | 4.75397E-09 | 0 |
| 14 | -0.578 | 4.09529E-06 | -3.74743E-09 | 0 |
| 18 | -5.841 | 3.85564E-06 | 1.35308E-09 | 0 |
| 19 | 0 | -5.49975E-06 | 9.32029E-09 | 0 |
| 24 | 0 | -6.28772E-06 | 0 | 0 |
| 25 | 0 | 7.74267E-06 | 0 | 0 |
| 26 | 0.304 | 1.88714E-05 | 8.00602E-09 | 0 |
| 27 | 0 | -2.1958E-05 | 9.18849E-09 | -5.39544E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.93 | mm | 0.18 | printed | lens table in text.md |
| beta | magnification | object at the printed distance | -0.35 |  | 0.007 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

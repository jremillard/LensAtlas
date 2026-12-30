# Wide-angle lens, 9 elements, 20.09999 mm, f/4

- lens: US5923479A/example-2
- source: US5923479A
- example: Example 2 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.09999
- f_number: 4
- half_field_deg: 28.909
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 9
elements and 1 aspheric surface. The focal length is 20.09999 mm at f/4, with a half field of 28.909
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive surface is written as in the patent: a layer without thickness that has the index
  1001 at the d line (587.6 nm) and an Abbe number of -3.45. At another wavelength its index minus 1
  grows in proportion to the wavelength.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.909 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.1835 | 3.6624 | 1.48749 / 70.23 | element 1 |
| 2 | -453.8146 | 3.5 | air |  |
| 3 | 75.115 | 1.6712 | 1.62041 / 60.28 | element 2 |
| 4 | 24.435 | 5.015 | air |  |
| 5 | -3055.3564 | 1.5 | 1.72 / 46.04 | element 3 |
| 6 | 29.1066 | 22.4457 | air |  |
| 7 | -516.9597 | 5 | 1.76182 / 26.52 | element 4 |
| 8 | -59.9109 | 30.3432 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 37.2341 | 1.7 | 1.7 / 48.08 | element 5 |
| 11 | 24.7815 | 2.5 | air |  |
| 12 | -116.7301 | 5 | 1.78472 / 25.68 | element 6 |
| 13 | -98.1781 | 8.4026 | air |  |
| 14 | 40.4685 | 5 | 1.48749 / 70.23 | element 7 |
| 15 | -50.8073 | 16.1075 | air |  |
| 16 | 50.0784 | 1.6 | 1.76182 / 26.52 | element 8 |
| 17 | 25.7795 | 2.9061 | air |  |
| 18 | 35.6972 | 4.9318 | 1.48749 / 70.23 | element 9 |
| 19 | -61.0752 | 2.2144 | air |  |
| 20 | 1421000 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index, asphere |
| 21 | infinity | 2 | 1.694 / 56.29 | plate that carries the diffractive surface |
| 22 | infinity | 1.5 | air |  |
| 23 | infinity | 10 | 1.51633 / 64.14 | filter or prism block |
| 24 | infinity | 1 | air |  |
| 25 | infinity | 50 | 1.58267 / 46.42 | filter or prism block |
| 26 | infinity | 1.4999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | -1 | -2.6702E-10 | 8.7039E-13 | 3.0516E-15 | -1.266E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.09999 | mm | 0.0804 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 1.4999 | mm | 0.12059994 | printed | Example 2 in text.md |
| fg1 | focal length of the front group, surfaces 1 to 8 |  | -68.319 | mm | 0.547 | printed | Example 2 in text.md |
| fg2 | focal length of the rear group, surfaces 10 to 26, with the diffractive surface |  | 44.603 | mm | 0.357 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the plane plate (surface 23) is printed as 1.51663. Used here: 1.51633, as in the
  other examples.
- The aspheric terms of the diffractive surface belong to that layer and set the spacing of its
  lines.
- The table was read by an AI from the text of the patent and traced before it was taken.

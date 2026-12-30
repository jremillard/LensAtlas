# Multiple image system, lens group and lens array, 0.2 times

- lens: US6016224A/example-11
- source: US6016224A
- example: Example 11 in text.md
- type: relay lens
- elements: 8
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- magnification: -0.2
- wavelength_um: 0.5876
- reading: AI

## Description

A relay system by Olympus Optical Co., Ltd. for optical computing. A large lens group makes the
light from an object parallel, and an array of small lenses behind it forms many small copies of the
picture side by side, 0.2 times as large. The table gives the group and one lens of the array, which
is made of gradient glass: its index falls from the axis to the edge.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient glass: n(r) = N0 + N1 r² + N2 r⁴, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 28.574 from surface 1.
- Stop: surface 14.
- Aperture: numerical aperture 0.049. It is printed for the side of the image.
- Field: image heights up to 1.136.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 363.534 | 10.52 | 1.79952 / 42.24 | element 1 |
| 2 | -57.485 | 0.1 | air |  |
| 3 | 44.559 | 7.778 | 1.7725 / 49.58 | element 2 |
| 4 | -1342.402 | 0.1 | air |  |
| 5 | 29.301 | 8.351 | 1.6968 / 55.48 | element 3 |
| 6 | -28232.124 | 3.2 | 1.84666 / 23.88 | element 4 |
| 7 | 19.554 | 14.329 | air |  |
| 8 | -21.384 | 9.766 | 1.74 / 28.29 | element 5 |
| 9 | -364.795 | 1.423 | air |  |
| 10 | -74.235 | 8.817 | 1.834 / 37.2 | element 6 |
| 11 | -39.669 | 0.1 | air |  |
| 12 | 406.78 | 7.766 | 1.83481 / 42.79 | element 7 |
| 13 | -74.063 | 10 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | infinity | 1.458 | gradient 1 | lens of the array, element 8 |
| 16 | infinity | 9.691 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.6563 | 1.6461 | -0.0431 | 0.000451 |
| 1 | 0.5876 | 1.65 | -0.03433 | 0.000452 |
| 1 | 0.4861 | 1.6591 | -0.03438 | 0.000453 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at the given distance | -0.2 |  | 0.003 | printed | Example 11 in text.md, beta |
| f_array | focal length of one lens of the array | surface 15 to 16 | 10 | mm | 0.15 | printed | Example 11 in text.md, f_I |
| image | distance of the image from the last surface | paraxial, object at the given distance | 9.691 | mm | 0.02 | printed | Example 11 in text.md, d_i |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens array is shown by the one lens on the axis; the real part has many of them side by side
  in a plane, and each forms its own small copy of the picture. The light between the two groups is
  parallel.
- Stop: the patent prints it in front of the array lens.
- Calculated: magnification -0.2026; the front group has the printed focal length of 50 mm and the
  array lens that of 10 mm. Real rays from the axis meet in the printed image plane.
- The patent prints N_10d without its minus sign in the list; the lines for the other colors and the
  value repeated below have it.
- The array lens has a calculated focal length of 10.14 mm; the magnification is -0.2026.
- The table was read by an AI from the text of the patent and traced before it was taken.

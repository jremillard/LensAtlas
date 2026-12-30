# Multiple image system, lens group and lens array, 0.1 times

- lens: US6016224A/example-5
- source: US6016224A
- example: Example 5 in text.md
- type: relay lens
- elements: 3
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- magnification: -0.1
- wavelength_um: 0.5876
- reading: AI

## Description

A relay system by Olympus Optical Co., Ltd. for optical computing. A large lens group makes the
light from an object parallel, and an array of small lenses behind it forms many small copies of the
picture side by side, 0.1 times as large. The table gives the group and one lens of the array, which
is made of gradient glass: its index falls from the axis to the edge.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Gradient glass: n(r) = N0 + N1 r² + N2 r⁴, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 96.524 from surface 1.
- Stop: surface 4.
- Aperture: numerical aperture 0.07. It is printed for the side of the image.
- Field: image heights up to 1.42.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 210.593 | 4.442 | 1.5168 / 64.12 | element 1 |
| 2 | -31.035 | 1.7 | 1.64769 / 33.8 | element 2 |
| 3 | -54.869 | 5 | air |  |
| 4 | infinity | 0.096 | air | stop |
| 5 | -2.695 | 2.871 | gradient 1 | lens of the array, element 3 |
| 6 | -36.027 | 11.471 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.6563 | 1.6461 | -0.04962 | 0.001683 |
| 1 | 0.5876 | 1.65 | -0.04981 | 0.001685 |
| 1 | 0.4861 | 1.6591 | -0.05025 | 0.001688 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_array | focal length of one lens of the array | surface 5 to 6 | 10 | mm | 0.02 | printed | Example 5 in text.md, f_I |
| image | distance of the image from the last surface | paraxial, object at the given distance | 11.471 | mm | 0.02 | printed | Example 5 in text.md, d_i |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens array is shown by the one lens on the axis; the real part has many of them side by side
  in a plane, and each forms its own small copy of the picture. The light between the two groups is
  parallel.
- Stop: the patent prints it in front of the array lens.
- Calculated: magnification -0.0995; the front group has the printed focal length of 100 mm and the
  array lens that of 10 mm. Real rays from the axis meet in the printed image plane.
- The patent prints a magnification of -0.200. The printed focal lengths, 100 and 10 mm, and the
  trace give -0.100, so the printed value is a misprint and is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.

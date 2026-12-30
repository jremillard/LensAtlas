# Multiple image system, lens group and lens array, 0.1 times

- lens: US6016224A/example-3
- source: US6016224A
- example: Example 3 in text.md
- type: relay lens
- elements: 4
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- magnification: -0.1
- wavelength_um: 0.6563
- reading: AI

## Description

A relay system by Olympus Optical Co., Ltd. for optical computing. A large lens group makes the
light from an object parallel, and an array of small lenses behind it forms many small copies of the
picture side by side, 0.1 times as large. The table gives the group and one lens of the array, which
is made of gradient glass: its index falls from the axis to the edge.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the C line (656.3 nm).
- Gradient glass: n(r) = N0 + N1 r² + N2 r⁴, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 61.9407 from surface 1.
- Stop: surface 7.
- Aperture: numerical aperture 0.069. It is printed for the side of the image.
- Field: image heights up to 1.42.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.3792 | 6.038 | 1.810753 | element 1 |
| 2 | -68.7 | 6.3986 | air |  |
| 3 | -33.2868 | 6.1175 | 1.714361 | element 2 |
| 4 | 60.121 | 20.0539 | air |  |
| 5 | -175.1798 | 6.5098 | 1.725104 | element 3 |
| 6 | -38.0591 | 5 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | -2.6918 | 2.8726 | gradient 1 | lens of the array, element 4 |
| 9 | -41.9494 | 11.44652 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.6563 | 1.6461 | -0.05013 | 0.001723 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at the given distance | -0.1 |  | 0.0008 | printed | Example 3 in text.md, beta |
| f_array | focal length of one lens of the array | surface 8 to 9 | 10 | mm | 0.02 | printed | Example 3 in text.md, f_I |
| image | distance of the image from the last surface | paraxial, object at the given distance | 11.44652 | mm | 0.02 | printed | Example 3 in text.md, d_i |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens array is shown by the one lens on the axis; the real part has many of them side by side
  in a plane, and each forms its own small copy of the picture. The light between the two groups is
  parallel.
- Stop: the patent prints it in front of the array lens.
- Calculated: magnification -0.0999; the front group has the printed focal length of 100 mm and the
  array lens that of 10 mm. Real rays from the axis meet in the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.

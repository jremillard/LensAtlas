# Multiple image system, lens group and lens array, 0.1923 times

- lens: US6016224A/example-4
- source: US6016224A
- example: Example 4 in text.md
- type: relay lens
- elements: 8
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: finite
- magnification: -0.1923
- wavelength_um: 0.6563
- reading: AI

## Description

A relay system by Olympus Optical Co., Ltd. for optical computing. A large lens group makes the
light from an object parallel, and an array of small lenses behind it forms many small copies of the
picture side by side, 0.1923 times as large. The table gives the group and one lens of the array,
which is made of gradient glass: its index falls from the axis to the edge.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the C line (656.3 nm).
- Gradient glass: n(r) = N0 + N1 r² + N2 r⁴, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 37 from surface 1.
- Stop: surface 14.
- Aperture: numerical aperture 0.065. It is printed for the side of the image.
- Field: image heights up to 1.42.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 545.07031 | 4 | 1.79387 | element 1 |
| 2 | -77.35076 | 0.1 | air |  |
| 3 | 34.125 | 6.5 | 1.7678 | element 2 |
| 4 | 121.1521 | 0.1 | air |  |
| 5 | 29.47525 | 6 | 1.69297 | element 3 |
| 6 | 90 | 1.65 | 1.83653 | element 4 |
| 7 | 20.41626 | 17.7 | air |  |
| 8 | -20.50968 | 1.7 | 1.73244 | element 5 |
| 9 | -88.94227 | 1.5 | air |  |
| 10 | -52.65471 | 6 | 1.82738 | element 6 |
| 11 | -28.76891 | 0.1 | air |  |
| 12 | -827.04877 | 5.5 | 1.82898 | element 7 |
| 13 | -62.73182 | 10 | air |  |
| 14 | infinity | 0.07 | air | stop |
| 15 | -2.6946 | 2.8718 | gradient 1 | lens of the array, element 8 |
| 16 | -36.0265 | 11.47274 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.6563 | 1.6461 | -0.04962 | 0.001683 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at the given distance | -0.1923 |  | 0.0008 | printed | Example 4 in text.md, beta |
| f_array | focal length of one lens of the array | surface 15 to 16 | 10 | mm | 0.02 | printed | Example 4 in text.md, f_I |
| image | distance of the image from the last surface | paraxial, object at the given distance | 11.47274 | mm | 0.02 | printed | Example 4 in text.md, d_i |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens array is shown by the one lens on the axis; the real part has many of them side by side
  in a plane, and each forms its own small copy of the picture. The light between the two groups is
  parallel.
- Stop: the patent prints it in front of the array lens.
- Calculated: magnification -0.1923; the front group has the printed focal length of 52 mm and the
  array lens that of 10 mm. Real rays from the axis meet in the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.

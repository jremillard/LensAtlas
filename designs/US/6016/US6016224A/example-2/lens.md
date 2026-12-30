# Multiple image system, lens group and lens array, 0.2 times

- lens: US6016224A/example-2
- source: US6016224A
- example: Example 2 in text.md
- type: relay lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.2
- wavelength_um: 0.6563
- reading: AI

## Description

A relay system by Olympus Optical Co., Ltd. for optical computing. A large lens group makes the
light from an object parallel, and an array of small lenses behind it forms many small copies of the
picture side by side, 0.2 times as large. The table gives the group and one lens of the array.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the C line (656.3 nm).

## System

- Object at a distance of 96.524277 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.035. It is printed for the side of the image.
- Field: image heights up to 1.42.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 210.59274 | 4.441881 | 1.514322 | element 1 |
| 2 | -31.03507 | 1.7 | 1.64209 | element 2 |
| 3 | -54.86865 | 20 | air |  |
| 4 | 10.27709 | 0.95 | 1.513855 | lens of the array, element 3 |
| 5 | infinity | 19.37604 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at the given distance | -0.2 |  | 0.0008 | printed | Example 2 in text.md, beta |
| f_array | focal length of one lens of the array | surface 4 to 5 | 20 | mm | 0.02 | printed | Example 2 in text.md, f_I |
| image | distance of the image from the last surface | paraxial, object at the given distance | 19.37604 | mm | 0.02 | printed | Example 2 in text.md, d_i |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens array is shown by the one lens on the axis; the real part has many of them side by side
  in a plane, and each forms its own small copy of the picture. The light between the two groups is
  parallel.
- Stop: not printed.
- Calculated: magnification -0.2000; the front group has the printed focal length of 100 mm and the
  array lens that of 20 mm. Real rays from the axis meet in the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.

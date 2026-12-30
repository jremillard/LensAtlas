# Multiple image system, lens group and lens array, 0.1586 times

- lens: US6016224A/example-1
- source: US6016224A
- example: Example 1 in text.md
- type: relay lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.1586
- wavelength_um: 0.6563
- reading: AI

## Description

A relay system by Olympus Optical Co., Ltd. for optical computing. A large lens group makes the
light from an object parallel, and an array of small lenses behind it forms many small copies of the
picture side by side, 0.1586 times as large. The table gives the group and one lens of the array.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the C line (656.3 nm).

## System

- Object at a distance of 99.329325 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.044. It is printed for the side of the image.
- Field: image heights up to 1.13.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 491.915 | 1.507147 | 1.810042 | element 1 |
| 2 | -96.83978 | 10 | air |  |
| 3 | 12.39611 | 1.2 | 1.7822 | lens of the array, element 2 |
| 4 | infinity | 15.174733 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at the given distance | -0.1586 |  | 0.0012 | printed | Example 1 in text.md, beta, the minus sign added |
| f_array | focal length of one lens of the array | surface 3 to 4 | 15.86 | mm | 0.02 | printed | Example 1 in text.md, f_I |
| image | distance of the image from the last surface | paraxial, object at the given distance | 15.174733 | mm | 0.02 | printed | Example 1 in text.md, d_i |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens array is shown by the one lens on the axis; the real part has many of them side by side
  in a plane, and each forms its own small copy of the picture. The light between the two groups is
  parallel.
- Stop: not printed.
- Calculated: magnification -0.1585; the front group has the printed focal length of 100 mm and the
  array lens that of 15.86 mm. Real rays from the axis meet in the printed image plane.
- Surface 3: the patent prints the index 1.810042, the same as for surface 1. With it the array lens
  has f = 15.30 instead of the printed 15.86 and the image is 0.54 mm off. With 1.7822, calculated
  here, the focal length, the magnification and the image distance follow, so the index was printed
  twice by mistake.
- The magnification is printed as 0.1586 without a minus sign; the image is upside down.
- The table was read by an AI from the text of the patent and traced before it was taken.

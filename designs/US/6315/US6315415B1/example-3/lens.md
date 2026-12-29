# Wide-angle projection lens for reflective liquid crystal panels, screen at 845 mm

- lens: US6315415B1/example-3
- source: US6315415B1
- example: example 3, projection optical system OP1, table 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 27.933
- wavelength_um: 0.5876
- reading: AI

## Description

The projection lens of a projector with reflective liquid crystal panels, by Minolta. The light that
lights the panels enters through a polarizing prism in front of the stop. The front group has almost
no power. The long glass block behind the lens is the prism that splits and joins the colors. The
table runs from the screen to the panels.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 845 from surface 1.
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 20.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.65689 | 10 | 1.834387 / 41.41 |  |
| 2 | 28.68577 | 9.940042 | air | asphere |
| 3 | 214.83798 | 2.8 | 1.710031 / 52.64 |  |
| 4 | 32.58226 | 24.06043 | air |  |
| 5 | 76.90179 | 6.75111 | 1.850000 / 40.04 |  |
| 6 | -147.6845 | 0.1 | air |  |
| 7 | infinity | 30.336 | 1.516800 / 65.26 | polarizing prism |
| 8 | infinity | 0 | air |  |
| 9 | infinity | 31.638659 | air | aperture stop |
| 10 | 171.65358 | 12.054459 | 1.627529 / 57.23 |  |
| 11 | -39.68992 | 1.3528 | air |  |
| 12 | -35.01697 | 2.8 | 1.764543 / 24.23 |  |
| 13 | -1962.54668 | 0.744422 | air |  |
| 14 | 108.9945 | 14.011345 | 1.708361 / 53.27 |  |
| 15 | -62.87504 | 2.416859 | air |  |
| 16 | 84.33803 | 5.145542 | 1.49140 / 59.93 | asphere |
| 17 | 746.3326 | 8.959087 | air |  |
| 18 | infinity | 41.225245 | 1.516800 / 64.12 | color prism |
| 19 | infinity | 5.999997 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.21996E-06 | -7.8862E-09 | 4.52734E-12 | 2.81555E-15 | -1.80179E-17 |
| 16 | 0 | -2.39194E-06 | -5.23377E-10 | -5.3322E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.933 | mm | 0.06 | printed | Table 2 in text.md |
| bf | paraxial image from the last surface of the table |  | 5.999997 | mm | 0.05 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the refractive power 1/f = 0.0358 per mm instead of the focal length. The
  expected focal length is calculated from it.
- A6 of surface 16 is printed as -0.523377e-8. With -0.523377e-9 the pictures of points up to the
  corner of the panel are sharp within 0.06 mm at a stop diameter of 8.4 mm, with the printed value
  they are blurred by up to 3 mm. So -0.523377e-9 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.

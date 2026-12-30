# End lens with cylinders for the illumination of a stereo microscope, 68.9 and 90 mm

- lens: US6809861B2/table-6
- source: US6809861B2
- example: Table 6, in text.md
- type: microscope illuminator
- elements: 3
- surfaces: sphere, cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 68.9
- wavelength_um: 0.48
- reading: AI

## Description

The last part of the illumination of a fluorescence stereo microscope by Olympus Corporation, from
the patent "Optical apparatus". The light comes to the sample at an angle of 40 degrees from the
side, which would make a round spot an ellipse. Two lenses of silicone with cylinder surfaces
correct that: the focal length is 68.9 mm in one direction and 90 mm in the other.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 480 nm, the Abbe number at the d line (587.6 nm).
- y and x are the two directions across the axis. A cylinder has a radius in one of them and none in
  the other.
- Asphere: z = c s² / (1 + sqrt(1 - (1+K) c² s²)) + sum of A_n s^n, where c = 1/radius. The s of
  surface 9 is x, the s of surface 14 is y, the direction in which the cylinder is curved.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter 19.98.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | air |  |
| 2 | infinity | -10 | air | stop |
| 3 | 55.175 | 2.5 | 1.60711 / 39.21 | element 1 |
| 4 | 27.629 | 11 | air |  |
| 5 | infinity | 15 | 1.52236 / 64.14 |  |
| 6 | infinity | 15 | 1.52236 / 64.14 |  |
| 7 | infinity | 5 | air |  |
| 8 | y: 71.316, x: infinity | 8.5 | 1.41623 / 50.49 | element 2, cylinder |
| 9 | y: infinity, x: -36.752 | 8 | air | asphere, cylinder |
| 10 | infinity | 16 | 1.52236 / 64.14 |  |
| 11 | infinity | 16 | 1.52236 / 64.14 |  |
| 12 | infinity | 6.5 | air |  |
| 13 | y: infinity, x: 101.454 | 8.5 | 1.41623 / 50.49 | element 3, cylinder |
| 14 | y: -64.667, x: infinity | 3.5 | air | asphere, cylinder |
| 15 | infinity | 16 | 1.52236 / 64.14 |  |
| 16 | infinity | 16 | 1.52236 / 64.14 |  |
| 17 | infinity | 78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 9 | 0 | -0.00052471 | 4.199e-07 | -5.7787e-09 | 3.6132e-11 | -7.439e-14 |
| 14 | 0 | -0.0061257 | 1.349e-06 | -6.6113e-09 | 3.5463e-11 | -5.8248e-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_y | focal length in the y plane |  | 68.9 | mm | 0.276 | printed | lens table of Table 6 in text.md |
| f_x | focal length in the x plane |  | 90 | mm | 0.36 | printed | lens table of Table 6 in text.md |
| bf_y | paraxial focus in the y plane, from the last surface |  | 78 | mm | 0.3 | printed | Table 6 |
| bf_x | paraxial focus in the x plane, from the last surface |  | 78 | mm | 0.3 | printed | Table 6 |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a table for each direction, RDY and RDX. They are y and x here.
- The entrance pupil diameter is 2 × focal length × the largest numerical aperture at the sample,
  0.145 in y and 0.111 in x. Both give 20.0 mm.
- A2 is an r² term. It adds to the curvature of the printed radius. With it both focal lengths and
  the distance of the sample fit the printed ones.
- In the table for x surface 1 has the thickness 10.1 and surface 2 has -10.1, in the table for y 10
  and -10. The light is parallel there, so nothing depends on it.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Small fast projection lens f/1.1, 4.6 mm, embodiment 4

- lens: US12585095B2/embodiment-4
- source: US12585095B2
- example: Table 4 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 1.1
- wavelength_um: 0.5876
- reading: AI

## Description

Three plastic lenses for a small projector, with the stop in front and a glass plate over the
display. By Nissei Technology Corporation, from the patent "Projection optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.821 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.681 | 1.986 | 1.545 / 56 | element 1, asphere |
| 2 | 31.18 | 1.156 | air | asphere |
| 3 | -1.082 | 0.392 | 1.636 / 24 | element 2, asphere |
| 4 | -1.182 | 0.065 | air | asphere |
| 5 | 5.868 | 1.733 | 1.636 / 24 | element 3, asphere |
| 6 | 8.309 | 0.771 | air | asphere |
| 7 | infinity | 0.7 | 1.516 / 64.1 | element 4 |
| 8 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.5946 | -1.373E-03 | 3.537E-03 | -1.782E-03 | 4.467E-04 | -4.763E-05 | 0 |
| 2 | -5 | -5.138E-03 | 5.113E-04 | -1.237E-03 | 2.329E-04 | -1.36E-05 | 0 |
| 3 | -0.8897 | 6.499E-02 | -1.784E-02 | 2.458E-02 | -8.543E-03 | 9.564E-04 | 0 |
| 4 | -2.731 | -6.416E-02 | 2.879E-02 | 2.784E-03 | -2.896E-04 | -3.75E-04 | 6.652E-05 |
| 5 | 0.6575 | -2.162E-02 | 5.317E-03 | -1.955E-03 | 4.556E-04 | -1.065E-04 | 1.205E-05 |
| 6 | -5.005 | -3.582E-02 | 8.991E-03 | -2.436E-03 | 4.038E-04 | -4.095E-05 | 1.853E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 4.6 | mm | 0.046 | printed | Table 4 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.2 | mm | 0.13 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the stop as surface 1; surface 1 here is its surface 2.
- The printed focal lengths of the lens and of its elements are about 0.8 % shorter than those from
  the table. They seem to belong to a shorter wavelength than the printed indices (d line).
- The distance of the projection surface is not printed. The image is calculated for an object at
  infinity.
- Rays at the edge of the pupil miss the picture from about 15 degrees on; the rims of the lenses
  must cut them off.
- The table was read by an AI from the text of the patent and traced before it was taken.

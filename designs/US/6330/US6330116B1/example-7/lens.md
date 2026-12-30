# Near-field disc lens of a gradient rod and a high-index half ball, NA 1.699

- lens: US6330116B1/example-7
- source: US6330116B1
- example: Example 7, in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: finite
- numerical_aperture: 1.699
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by Nippon Sheet Glass for near-field optical recording. A rod of gradient-index glass
makes the beam converge, and a half ball of a crystal with a very high index brings it to a focus in
its own flat face, which nearly touches the disc. The aperture inside the crystal is far above 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The wavelength of the indexes is not printed. The d line is written here only as a place holder.
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ + ... in the rod, where r is the distance from
  the axis.
- All lengths are in units of the radius of the rod. The patent says that this radius is 0.05 to 0.5
  mm in practice.

## System

- Object at a distance of 4 from surface 1.
- Stop: surface 1.
- Aperture: 1.77 mm diameter at the stop.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness. It lies inside the high-index material,
  at its flat face.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.8463 | gradient | gradient-index rod, radius 1 |
| 2 | infinity | 0 | air |  |
| 3 | 0.6 | 0.6 | 3.75 | half ball of high index; the image is in its flat far face, which lies on the disc |

The rod is gradient glass of the table below. The other material is an index.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 | N6 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.64 | -7.38E-02 | 2.52396E-03 | 1.135782E-04 | 3.168832E-06 | -3.219942E-08 | -1.025874E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na | numerical aperture at the image | marginal ray | 1.699 |  | 0.0068 | printed | Table 3 in text.md |
| wfe | focus | on the axis, through the focus | 0 |  | 0.01 | printed | "with a focused image being created in the planar surface of the planoconvex lens" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index as n² = n0² {1 - (g r)² + h4 (g r)⁴}, with n0 = 1.64, g = 0.3, h4 =
  0.63. The table of N0, N1, N2 and so on is the power series of this formula up to r¹², calculated
  here.
- The wavelength and the materials are not printed.
- Traced: every ray up to the edge meets the axis within 0.001 of the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.

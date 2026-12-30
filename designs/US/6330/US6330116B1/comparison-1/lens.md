# Disc lens of one gradient rod, NA 0.629

- lens: US6330116B1/comparison-1
- source: US6330116B1
- example: Comparative Example 1, in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: finite
- numerical_aperture: 0.629
- wavelength_um: 0.5876
- reading: AI

## Description

A comparison example of a patent by Nippon Sheet Glass: a single rod of gradient-index glass that
focuses laser light in air.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The wavelength of the indexes is not printed. The d line is written here only as a place holder.
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ + ... in the rod, where r is the distance from
  the axis.
- All lengths are in units of the radius of the rod. The patent says that this radius is 0.05 to 0.5
  mm in practice.

## System

- Object at a distance of 5.2 from surface 1.
- Stop: surface 1.
- Aperture: 1.9 mm diameter at the stop.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.217 | gradient | gradient-index rod, radius 1 |
| 2 | infinity | 0.235 | air |  |

The rod is gradient glass of the table below. The other material is an index.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 | N6 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -1.36E-01 | 7.616E-03 | 6.0928E-04 | 3.168256E-05 | -1.949696E-07 | -2.667184E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na | numerical aperture at the image | marginal ray | 0.629 |  | 0.00252 | printed | Table 4 in text.md |
| wfe | focus | on the axis, through the focus | 0 |  | 0.01 | printed | "with a focused image being created in the planar surface of the planoconvex lens" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index as n² = n0² {1 - (g r)² + h4 (g r)⁴}, with n0 = 1.7, g = 0.4, h4 =
  0.6. The table of N0, N1, N2 and so on is the power series of this formula up to r¹², calculated
  here.
- The wavelength and the materials are not printed.
- Traced: every ray up to the edge meets the axis within 0.0035 of the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Two-lens compact camera zoom of gradient glass, 36.35-67.4 mm, embodiment 1

- lens: US6166862A/embodiment-1
- source: US6166862A
- example: Embodiment 1
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: radial gradient index
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact camera that consists of only two lenses. Both are made of glass whose
index changes with the distance from the axis. The distance between them changes for zooming. It is
nearly the design of the sister patent US5973849A, embodiment 1, with other aspheric terms and
gradients. From Minolta.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.5876, 0.6563 and 0.4861 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d4 |
|---|---|---|---|---|
| 1 | 36.35 | 4.6 | 19.328 | 6.98804 |
| 2 | 49.395 | 6 | 15.537 | 17.4456 |
| 3 | 67.425 | 8.53 | 12.712 | 31.8999 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 339.362 | 12.771 | gradient 1 | asphere |
| 2 | -15.902 | d2 | air | asphere |
| 3 | -17.625 | 4 | gradient 2 |  |
| 4 | 37.098 | d4 | air | asphere |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -2.419084E-04 | 6.003148E-07 | -4.975216E-08 | 8.049209E-10 | -5.229846E-12 |
| 2 | 0 | 7.732985E-05 | 5.875306E-07 | -3.06173E-08 | -1.238868E-10 | 1.741423E-11 |
| 4 | 0 | -2.743715E-04 | 1.855858E-06 | -1.953651E-08 | 1.052459E-10 | 1.633052E-13 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | 5.1100499E-04 | -1.411985E-05 | -1.257801E-08 | 2.7685556E-10 |
| 1 | 0.6563 | 1.76781 | 5.0226358E-04 | -1.411985E-05 | -1.2578E-08 | 2.7685556E-10 |
| 1 | 0.4861 | 1.78333 | 5.3287161E-04 | -1.411985E-05 | -1.2578E-08 | 2.7685556E-10 |
| 2 | 0.5876 | 1.5168 | 5.3808011E-04 | 2.5868273E-05 | -9.4117797E-09 | -4.8052805E-10 |
| 2 | 0.6563 | 1.51432 | 5.3575456E-04 | 2.5868263E-05 | -9.4117797E-09 | -4.8052805E-10 |
| 2 | 0.4861 | 1.52237 | 5.4522546E-04 | 2.5828263E-05 | -9.4117797E-09 | -4.8052805E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.35 | mm | 0.145 | printed | heading of the table |
| f_2 | focal length | position 2 | 49.395 | mm | 0.198 | printed | heading of the table |
| f_3 | focal length | position 3 | 67.425 | mm | 0.27 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the shortest focal length as 35.35 mm. The lens gives 36.35 mm, and the sister
  patent US5973849A prints 36.3 mm for the same design, so 36.35 is used here.
- The table prints A4 of surface 1 as +2.419084e-4 and A10 as 8.049209e+10. The sister patent
  US5973849A has -0.25285e-3 and 8.3994e-10 for the same surface. With the minus signs the light
  from the axis is less than one wave out of focus, as printed it is not focused at all, so both are
  corrected here.
- N2 of the first gradient at 486.1 nm is printed without the minus sign that it has at the two
  other wavelengths. It is added here.
- The table prints N3 of the second gradient at 486.1 nm with 10^-8. The other two colors have the
  same number with 10^-9, which is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.

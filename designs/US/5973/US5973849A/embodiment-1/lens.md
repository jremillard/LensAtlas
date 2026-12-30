# Two-group compact camera zoom with gradient glass, 36.3-67.4 mm, embodiment 1

- lens: US5973849A/embodiment-1
- source: US5973849A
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

A short zoom lens for a compact camera. The first two lenses are single lenses of a glass whose
index changes with the distance from the axis. This saves lenses that would otherwise be needed
against color errors. From Minolta.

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
- Field: image heights up to 21.6.
- Wavelengths: 0.5876, 0.6563 and 0.4861 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d4 |
|---|---|---|---|---|
| 1 | 36.3 | 4.6 | 19.328 | 6.98805 |
| 2 | 49.4 | 6.25 | 15.537 | 17.4457 |
| 3 | 67.4 | 8.53 | 12.712 | 31.9003 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 339.361 | 12.771 | gradient 1 | asphere |
| 2 | -15.902 | d2 | air | asphere |
| 3 | -17.625 | 4 | gradient 2 |  |
| 4 | 37.097 | d4 | air | asphere |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -2.5285E-04 | 5.997E-07 | -4.9764E-08 | 8.3994E-10 | -5.2259E-12 |
| 2 | 0 | 9.7405E-05 | 5.2821E-07 | -3.064E-08 | -1.2389E-10 | 1.7413E-11 |
| 4 | 0 | -2.6704E-04 | 1.8646E-06 | -1.8335E-08 | 1.0045E-10 | -1.8774E-13 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | 5.1100499E-04 | -1.6086977E-05 | -8.4680401E-09 | 1.4629819E-10 |
| 1 | 0.6563 | 1.76781 | 5.0226358E-04 | -1.6086977E-05 | -8.4680401E-09 | 1.4629819E-10 |
| 1 | 0.4861 | 1.78333 | 5.3287162E-04 | -1.6086977E-05 | -8.4680401E-09 | 1.4629819E-10 |
| 2 | 0.5876 | 1.5168 | 5.3808011E-04 | 2.3405879E-05 | -6.5195979E-09 | -4.9353571E-10 |
| 2 | 0.6563 | 1.51432 | 5.3575456E-04 | 2.3405879E-05 | -6.5195979E-09 | -4.9353571E-10 |
| 2 | 0.4861 | 1.52237 | 5.4522546E-04 | 2.3405879E-05 | -6.5195979E-09 | -4.9353571E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.3 | mm | 0.145 | printed | heading of the table |
| f_2 | focal length | position 2 | 49.4 | mm | 0.198 | printed | heading of the table |
| f_3 | focal length | position 3 | 67.4 | mm | 0.27 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

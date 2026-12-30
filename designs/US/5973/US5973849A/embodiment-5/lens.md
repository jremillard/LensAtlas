# Three-group compact camera zoom with gradient glass, 38.9-133 mm, embodiment 5

- lens: US5973849A/embodiment-5
- source: US5973849A
- example: Embodiment 5
- type: zoom lens
- elements: 3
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

| position | focal length | F-number | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 39 | 3.6 | 3.826 | 25.419 | 4.50764 |
| 2 | 75.6 | 5.76 | 15.158 | 14.673 | 27.798 |
| 3 | 133.2 | 8.73 | 22.338 | 8.5 | 62.306 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.236 | 3.376 | gradient 1 | asphere |
| 2 | 31.69 | d2 | air | asphere |
| 3 | -38.66 | 10.371 | gradient 2 | asphere |
| 4 | -13.723 | d4 | air | asphere |
| 5 | -14.854 | 2.5 | gradient 3 | asphere |
| 6 | -143.032 | d6 | air | asphere |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.1101E-05 | -3.1213E-08 | -2.5714E-10 | -2.109E-12 | -1.0704E-14 |
| 2 | 0 | -9.2959E-06 | -7.0696E-08 | -7.14E-10 | -2.5534E-12 | 2.247E-14 |
| 3 | 0 | -7.2892E-05 | 1.8671E-07 | -1.0447E-08 | 2.1617E-10 | -1.9349E-12 |
| 4 | 0 | -7.9424E-06 | -2.5155E-07 | -1.9348E-09 | -5.9649E-11 | 1.1942E-12 |
| 5 | 0 | 1.414E-04 | -3.4045E-07 | 1.6645E-09 | -1.1636E-11 | 5.3017E-14 |
| 6 | 0 | 3.3472E-06 | -1.2069E-07 | 4.423E-10 | -1.6035E-12 | 3.1384E-15 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | 8.278E-04 | 2.786E-06 | 2.029E-08 | 1.615E-10 |
| 1 | 0.6563 | 1.76781 | 8.131E-04 | 2.769E-06 | 1.927E-08 | 1.64E-10 |
| 1 | 0.4861 | 1.78333 | 8.583E-04 | 2.927E-06 | 2.032E-08 | 1.696E-10 |
| 2 | 0.5876 | 1.7725 | 8.99E-04 | 5.589E-06 | 6.464E-08 | 1.029E-09 |
| 2 | 0.6563 | 1.76781 | 8.863E-04 | 5.523E-06 | 6.348E-08 | 1.03E-09 |
| 2 | 0.4861 | 1.78333 | 9.314E-04 | 5.693E-06 | 6.937E-08 | 1.004E-09 |
| 3 | 0.5876 | 1.5168 | 1.404E-03 | -1.377E-07 | 1.975E-09 | -1.597E-11 |
| 3 | 0.6563 | 1.51432 | 1.424E-03 | -4.095E-07 | 3.361E-09 | -1.845E-11 |
| 3 | 0.4861 | 1.52237 | 1.347E-03 | 6.362E-07 | -1.641E-09 | -1.015E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | heading of the table |
| f_2 | focal length | position 2 | 75.6 | mm | 0.302 | printed | heading of the table |
| f_3 | focal length | position 3 | 133.2 | mm | 0.533 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the longest focal length as 13.2 mm. The lens gives 133.19 mm, and 133.2 mm is
  meant.
- The table was read by an AI from the text of the patent and traced before it was taken.

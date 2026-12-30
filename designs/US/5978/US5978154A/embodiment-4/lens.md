# Compact camera zoom of gradient glass lenses, 36-68.2 mm, embodiment 4

- lens: US5978154A/embodiment-4
- source: US5978154A
- example: Embodiment 4
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact camera with very few lenses. The index of the glass changes with the
distance from the axis, which replaces further lenses that would correct the color errors. From
Minolta.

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
- Half field: see the table.
- Wavelengths: 0.5876, 0.6563 and 0.4861 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d7 |
|---|---|---|---|---|---|---|---|
| 1 | 35.995 | 4.1 | 32.1 | 51.867 | 4 | 7.166 | 36.5222 |
| 2 | 49.982 | 5.1 | 23.6 | 28.691 | 10.546 | 8.93 | 36.5376 |
| 3 | 68.22 | 5.8 | 17.4 | 11.8 | 16 | 14.141 | 36.5442 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.527 | 5 | gradient 1 | asphere |
| 2 | 37.291 | d2 | air | asphere |
| 3 | 13.303 | 11.65 | gradient 2 | asphere |
| 4 | 27.834 | d4 | air | asphere |
| 5 | -12.052 | 3.81 | 1.74400/44.93 | asphere |
| 6 | -12.366 | d6 | air | asphere |
| 7 | infinity | d7 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -2.0093614E-05 | 1.8539555E-08 | 1.458732E-11 | -5.3813924E-14 | 4.3566914E-17 |
| 2 | 0 | -2.8363515E-05 | 5.3734423E-08 | -7.8378549E-11 | 1.0768977E-13 | -3.6218087E-20 |
| 3 | 0 | -1.6428461E-05 | 3.5211001E-08 | 4.3864965E-09 | 6.2083049E-12 | -1.5675516E-13 |
| 4 | 0 | 1.4001076E-04 | 1.1415582E-06 | -1.0747127E-08 | -1.2891611E-10 | 2.5750993E-12 |
| 5 | 0 | -2.8437248E-05 | 1.5528714E-07 | -2.0834691E-09 | 1.5018871E-11 | -1.5995618E-12 |
| 6 | 0 | 1.470183E-06 | -6.1218425E-08 | 1.831425E-09 | -7.9571149E-12 | -2.2202161E-13 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65446 | 5.6373555E-04 | -6.129159E-07 | 4.9165569E-13 | -7.9133907E-13 |
| 1 | 0.6563 | 1.64881 | 5.6804756E-04 | -6.0363481E-07 | -3.5202135E-11 | -7.5282501E-13 |
| 1 | 0.4861 | 1.66814 | 5.4557457E-04 | -5.8617475E-07 | 1.6413222E-11 | -9.0016071E-13 |
| 2 | 0.5876 | 1.63854 | 4.3016585E-04 | -7.9710512E-07 | -1.7119799E-08 | 1.1606367E-09 |
| 2 | 0.6563 | 1.63507 | 4.1911533E-04 | -7.8523464E-07 | -1.8019875E-08 | 1.1558639E-09 |
| 2 | 0.4861 | 1.64655 | 4.5544121E-04 | -6.8775905E-07 | -1.7930027E-08 | 1.1905159E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.995 | mm | 0.144 | printed | heading of the table |
| f_2 | focal length | position 2 | 49.982 | mm | 0.2 | printed | heading of the table |
| f_3 | focal length | position 3 | 68.22 | mm | 0.273 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

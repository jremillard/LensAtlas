# Three-group compact camera zoom with gradient glass, 38.9-133 mm, embodiment 3

- lens: US5973849A/embodiment-3
- source: US5973849A
- example: Embodiment 3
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
| 1 | 38.9 | 3.6 | 4.902 | 25.325 | 5.75103 |
| 2 | 75.5 | 5.91 | 17.32 | 14.551 | 31.2427 |
| 3 | 133 | 9.18 | 25.192 | 8.52 | 69.0412 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.214 | 6 | gradient 1 | asphere |
| 2 | 182.059 | d2 | air | asphere |
| 3 | -38.891 | 13.766 | gradient 2 | asphere |
| 4 | -14.094 | d4 | air | asphere |
| 5 | -22.237 | 2.817 | gradient 3 | asphere |
| 6 | 58.823 | d6 | air | asphere |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.3708E-05 | -2.9259E-08 | -1.2399E-10 | -7.5694E-14 | 1.2456E-17 |
| 2 | 0 | -1.3611E-05 | -3.4168E-08 | -4.731E-11 | 2.8331E-14 | 1.3843E-17 |
| 3 | 0 | -6.8634E-05 | 6.2144E-08 | -8.5042E-09 | 1.9116E-10 | -1.4989E-12 |
| 4 | 0 | 5.6337E-06 | -9.2913E-09 | -4.9274E-09 | 3.5667E-11 | -2.7362E-14 |
| 5 | 0 | 7.2812E-05 | -5.064E-07 | 2.4029E-09 | 1.5908E-12 | -2.2905E-14 |
| 6 | 0 | 7.8956E-06 | -2.5503E-07 | 7.548E-10 | -8.0557E-14 | -2.2267E-15 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | 6.9828574E-04 | 7.409E-07 | 1.768E-09 | -1.104E-11 |
| 1 | 0.6563 | 1.76781 | 6.91E-04 | 7.24E-07 | 1.751E-09 | -1.102E-11 |
| 1 | 0.4861 | 1.78333 | 7.143E-04 | 7.671E-07 | 1.793E-09 | -1.092E-11 |
| 2 | 0.5876 | 1.7725 | 5.9657688E-04 | 2.994E-06 | 1.821E-08 | 6.426E-10 |
| 2 | 0.6563 | 1.76781 | 5.876E-04 | 2.906E-06 | 2.005E-08 | 6.061E-10 |
| 2 | 0.4861 | 1.78333 | 6.223E-04 | 3.063E-06 | 1.926E-08 | 6.599E-10 |
| 3 | 0.5876 | 1.5168 | 5.333E-04 | 1.747E-07 | 4.304E-09 | 9.428E-12 |
| 3 | 0.6563 | 1.51432 | 5.511E-04 | -7.028E-08 | 5.51E-09 | 7.383E-12 |
| 3 | 0.4861 | 1.52237 | 4.812E-04 | 8.257E-07 | 1.138E-09 | 1.51E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | heading of the table |
| f_2 | focal length | position 2 | 75.5 | mm | 0.302 | printed | heading of the table |
| f_3 | focal length | position 3 | 133 | mm | 0.532 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

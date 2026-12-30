# Two-group compact camera zoom with gradient glass, 36.3-67.4 mm, embodiment 2

- lens: US5973849A/embodiment-2
- source: US5973849A
- example: Embodiment 2
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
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

| position | focal length | F-number | d2 | d6 |
|---|---|---|---|---|
| 1 | 36.3 | 3.6 | 14.223 | 9.39905 |
| 2 | 49.4 | 4.89 | 9.748 | 21.7444 |
| 3 | 67.4 | 6.68 | 6.414 | 38.8049 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -190.026 | 12.756 | gradient 1 | asphere |
| 2 | -14.674 | d2 | air | asphere |
| 3 | -31.828 | 3.35 | 1.58340/30.23 |  |
| 4 | -22.123 | 4.45 | air | asphere |
| 5 | -10.085 | 1 | 1.74400/44.93 |  |
| 6 | -33.247 | d6 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.8672E-04 | -9.3347E-07 | 4.2649E-08 | -1.5572E-09 | 1.8548E-11 |
| 2 | 0 | 7.6907E-05 | -8.7215E-07 | 2.9849E-08 | -6.8341E-10 | 6.659E-12 |
| 4 | 0 | -9.1983E-05 | -1.3044E-06 | 7.2807E-08 | -2.0993E-09 | 4.1801E-11 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | 5.1100499E-04 | -8.4723594E-06 |
| 1 | 0.6563 | 1.76781 | 5.0226358E-04 | -8.47E-06 |
| 1 | 0.4861 | 1.78333 | 5.3287162E-04 | -8.47E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.3 | mm | 0.145 | printed | heading of the table |
| f_2 | focal length | position 2 | 49.4 | mm | 0.198 | printed | heading of the table |
| f_3 | focal length | position 3 | 67.4 | mm | 0.27 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A4 of surface 4 as 0.91983e-4. With it the light from the axis is up to 13 waves
  out of focus at the longest setting and 2 to 4 at the others. With the minus sign it is below half
  a wave at all three, so the lost sign is taken for a misprint and corrected here.
- The table prints A14 and A16 once, below three columns. They are left out here: each of the three
  places makes the picture on the axis worse or changes nothing.
- The table was read by an AI from the text of the patent and traced before it was taken.

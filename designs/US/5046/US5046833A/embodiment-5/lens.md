# Zoom lens with gradient glass, first group negative, embodiment 5

- lens: US5046833A/embodiment-5
- source: US5046833A
- example: Embodiment 5
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera (embodiment 5: for a small format) whose front group is negative. One
or two lenses are made of gradient glass whose index changes with the distance from the axis, so the
lens has few elements. From Olympus.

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
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d9 |
|---|---|---|---|---|---|---|
| 1 | 8 | 2.8 | 26.9 | 28.916 | 7.405 | 17.145 |
| 2 | 11 | not given | not given | 13.104 | 5.855 | 18.6944 |
| 3 | 16 | 3.22 | 14.1 | 1.218 | 3.273 | 21.2766 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.7726 | 2.8 | 1.49216/57.50 | asphere |
| 2 | 8.1009 | 4.5541 | air | asphere |
| 3 | 9.8093 | 3 | 1.58320/30.45 |  |
| 4 | 12.2101 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 26.2058 | 5.8782 | gradient 1 |  |
| 7 | -229.2697 | 1.6772 | air |  |
| 8 | -6.4708 | 5.3224 | gradient 2 |  |
| 9 | -14.0523 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.1845E-05 | -3.418E-07 | 3.4932E-09 |
| 2 | 0 | 2.0074E-06 | -1.9971E-08 | -2.2633E-08 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.64769 | -1.9099E-03 | -2.0215E-05 |
| 1 | 0.4861 | 1.66125 | -1.9132E-03 | -2.0215E-05 |
| 1 | 0.6563 | 1.64209 | -1.9085E-03 | -2.0215E-05 |
| 2 | 0.5876 | 1.64769 | -6.4312E-03 | 1.996E-05 |
| 2 | 0.4861 | 1.66125 | -6.455E-03 | 1.9931E-05 |
| 2 | 0.6563 | 1.64209 | -6.421E-03 | 1.9972E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.032 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 11 | mm | 0.044 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

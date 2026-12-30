# Two-group zoom lens with gradient glass, embodiment 5

- lens: US4976521A/embodiment-5
- source: US4976521A
- example: Embodiment 5
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A short zoom lens with a negative front group and a positive rear group, for a small image format
such as a video camera. The front group is a single lens of gradient glass in most embodiments;
without the gradient it would color the picture. From Olympus.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 1.9 | 13.3 | 35.092 | 0.819 | 4.018 | 1.20452 |
| 2 | 11.3 | not given | not given | 25.441 | 11.289 | 3.21 | 1.19423 |
| 3 | 16 | 2.6 | 7 | 15.453 | 20.456 | 4.031 | 1.19493 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -688.3714 | 2.7517 | 1.84666/23.88 |  |
| 2 | 304.5663 | 0.2 | air | asphere |
| 3 | 31.8048 | 1.2007 | gradient 1 |  |
| 4 | 14.8482 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 23.4433 | 17.7962 | 1.51633/64.15 | asphere |
| 7 | -27.3871 | d7 | air |  |
| 8 | 28.5543 | 4.089 | 1.60311/60.70 |  |
| 9 | -10.0297 | 1.3427 | 1.84666/23.88 |  |
| 10 | -21.9487 | d10 | air |  |
| 11 | infinity | 14.5 | 1.51633/64.15 |  |
| 12 | infinity | d12 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -8.1773E-05 | 5.731E-07 | -2.0374E-09 |
| 6 | 0 | -4.7973E-05 | 1.3884E-06 | -2.4428E-08 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | 3E-03 | 2.4947E-08 |
| 1 | 0.4861 | 1.78336 | 2.958E-03 | 6.0703E-07 |
| 1 | 0.6563 | 1.7678 | 3.018E-03 | -2.2452E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.032 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 11.3 | mm | 0.0452 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 8 is missing in the text of the table. The printed Abbe number 60.70 belongs
  to a glass with the index 1.60311, which makes the printed focal lengths right.
- The table was read by an AI from the text of the patent and traced before it was taken.

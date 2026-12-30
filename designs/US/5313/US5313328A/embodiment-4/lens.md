# Video zoom lens with one gradient-glass lens, embodiment 4

- lens: US5313328A/embodiment-4
- source: US5313328A
- example: Embodiment 4
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A fast zoom lens for a video camera. One lens is made of gradient glass, whose surfaces and whose
material act against each other: the lens has hardly any power, but it corrects the aberrations of
the others. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 11.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 1.8 | 25 | 0.6 | 2.841 | 13.565 | 2.439 |
| 2 | 18 | 1.8 | not given | 8.338 | 0.908 | 5.099 | 5.1 |
| 3 | 27 | 1.8 | 8.85 | 12.852 | 0.693 | 0.8 | 5.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.4298 | 1.3803 | 1.84666/23.78 |  |
| 2 | 15.955 | 1.4924 | air |  |
| 3 | 22.2822 | 4.4022 | 1.69680/55.52 |  |
| 4 | -436.2224 | d4 | air |  |
| 5 | 24.5429 | 0.8017 | 1.69680/55.52 |  |
| 6 | 8.4049 | 3.4908 | air |  |
| 7 | -15.0477 | 0.8 | 1.69680/55.52 |  |
| 8 | 20.7215 | d8 | air |  |
| 9 | 18.3996 | 1.8004 | 1.84666/23.78 |  |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 1.0004 | air | stop |
| 12 | 9.7248 | 4.3737 | 1.74950/35.27 |  |
| 13 | -29.9599 | 0.9808 | air |  |
| 14 | -12.4767 | 1 | gradient 1 |  |
| 15 | 11.9126 | 2.6141 | air |  |
| 16 | 100.4302 | 3.1076 | 1.69680/55.52 |  |
| 17 | -9.511 | 0.15 | air |  |
| 18 | 15.5598 | 1.8056 | 1.69680/55.52 |  |
| 19 | 30.3436 | d19 | air |  |
| 20 | infinity | 7.9 | 1.51633/64.15 |  |
| 21 | infinity | 1 | 1.51633/64.15 |  |
| 22 | infinity | 5.1 | 1.54771/62.83 |  |
| 23 | infinity | 0.9 | air |  |
| 24 | infinity | 0.7 | 1.51633/64.15 |  |
| 25 | infinity | 0.31 | air |  |
| 26 | infinity | 0.6 | 1.48749/70.20 |  |
| 27 | infinity | 0.01098418 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.84666 | 2.5334E-03 | -1.2212E-05 | -7.8528E-07 |
| 1 | 0.4861 | 1.8721 | 2.7079E-03 | -1.782E-05 | -7.3013E-07 |
| 1 | 0.6563 | 1.83649 | 2.4586E-03 | -9.8114E-06 | -8.0891E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

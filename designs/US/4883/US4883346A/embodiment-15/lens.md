# Zoom lens for compact cameras with gradient glass, embodiment 15

- lens: US4883346A/embodiment-15
- source: US4883346A
- example: Embodiment 15
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens with two groups for a compact 35 mm camera. The rear group has negative power and stands
close to the film, which keeps the camera flat. Lenses of gradient glass whose index changes with
the distance from the axis share the work of the rear group and take away its distortion. The back
focal length at the short end is printed as well. From Olympus.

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
- Stop: surface 7.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 2.39 | 15.778 | 7.00665 |
| 2 | 68 | 6.7 | 2.419 | 2.248 | 45.3417 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.0713 | 1.2 | 1.74100/52.68 |  |
| 2 | 17.6036 | 1.9141 | air |  |
| 3 | -21.1126 | 1.0015 | 1.80518/25.43 |  |
| 4 | -75.9944 | d4 | air |  |
| 5 | -266.3601 | 2.5587 | gradient 1 |  |
| 6 | -18.0025 | 0.4133 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -21.5336 | 2.1104 | 1.76200/40.10 |  |
| 9 | -15.2036 | 3.7292 | air |  |
| 10 | -12.4294 | 1.9043 | 1.77250/49.66 | asphere |
| 11 | -50.612 | d11 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 2.6892E-05 | -1.8363E-07 | 3.6859E-09 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.62299 | -1.6229E-03 | -3.2213E-07 |
| 1 | 0.4861 | 1.63045 | -1.6491E-03 | -4.9817E-07 |
| 1 | 0.6563 | 1.61974 | -1.6117E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 7 | mm | 0.05 | printed | f_BW in the heading of embodiment 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

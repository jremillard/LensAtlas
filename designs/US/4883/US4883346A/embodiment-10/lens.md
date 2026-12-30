# Zoom lens for compact cameras with gradient glass, embodiment 10

- lens: US4883346A/embodiment-10
- source: US4883346A
- example: Embodiment 10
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

| position | focal length | F-number | d7 | d9 | d11 |
|---|---|---|---|---|---|
| 1 | 35 | 4.5 | 10.825 | 5.154 | 8.19871 |
| 2 | 70 | 5.6 | 1.999 | 3.658 | 43.6592 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.5534 | 1.9516 | 1.78590/44.18 | asphere |
| 2 | 19.661 | 2.1992 | air |  |
| 3 | -18.3996 | 1.1993 | gradient 1 |  |
| 4 | -85.8395 | 2.6772 | air |  |
| 5 | 148.7574 | 1.8381 | gradient 2 |  |
| 6 | -16.8495 | 0.3849 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -45.1187 | 1.972 | gradient 3 |  |
| 9 | -17.2492 | d9 | air |  |
| 10 | -10.8982 | 1.5992 | 1.77250/49.66 |  |
| 11 | -43.9954 | d11 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.7568E-05 | 9.1207E-08 | 3.1951E-09 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.80518 | 1.6608E-03 | -1.7735E-05 |
| 1 | 0.4861 | 1.82775 | 1.6925E-03 | -1.7445E-05 |
| 1 | 0.6563 | 1.79609 | 1.6444E-03 | -1.7888E-05 |
| 2 | 0.5876 | 1.61484 | -2.1705E-03 | -1.1409E-05 |
| 2 | 0.4861 | 1.62325 | -2.1377E-03 | -1.1261E-05 |
| 2 | 0.6563 | 1.61124 | -2.1882E-03 | -1.1458E-05 |
| 3 | 0.5876 | 1.72342 | 2.7036E-03 | 1.2256E-05 |
| 3 | 0.4861 | 1.73689 | 2.6926E-03 | 1.2522E-05 |
| 3 | 0.6563 | 1.71783 | 2.7095E-03 | 1.2095E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 8.2 | mm | 0.05 | printed | f_BW in the heading of embodiment 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

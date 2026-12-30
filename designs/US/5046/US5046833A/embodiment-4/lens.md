# Zoom lens with gradient glass, first group negative, embodiment 4

- lens: US5046833A/embodiment-4
- source: US5046833A
- example: Embodiment 4
- type: zoom lens
- elements: 12
- surfaces: sphere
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
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 16.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 3.63 | 38 | 41.575 | 2.2 | 20.011 | 0.448 |
| 2 | 50 | not given | not given | 15.107 | 9.214 | 12.005 | 8.454 |
| 3 | 82.45 | 4.42 | 14.5 | 1.4 | 19.203 | 3 | 17.459 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.4915 | 2.2 | 1.77250/49.66 |  |
| 2 | 34.6951 | 6 | air |  |
| 3 | 274.1746 | 5.4 | 1.78472/25.68 |  |
| 4 | -68.6424 | 0.2 | air |  |
| 5 | -93.2278 | 2 | 1.77250/49.66 |  |
| 6 | 54.1957 | 0.2 | air |  |
| 7 | 30.8469 | 3.4 | 1.80518/25.43 |  |
| 8 | 34.9983 | d8 | air |  |
| 9 | 43.6433 | 1.4 | 1.83400/37.16 |  |
| 10 | 20.3149 | 8 | 1.69350/53.23 |  |
| 11 | -33.4371 | 0.3 | air |  |
| 12 | -33.0543 | 1.4 | 1.75520/27.51 |  |
| 13 | -112.8737 | 0.2 | air |  |
| 14 | 31.431 | 4.2 | 1.61700/62.79 |  |
| 15 | infinity | d15 | air |  |
| 16 | infinity | 2 | air | stop |
| 17 | -91.3712 | 2.6 | 1.80518/25.43 |  |
| 18 | -30.6029 | 1.2 | 1.74100/52.68 |  |
| 19 | 29.5275 | d19 | air |  |
| 20 | -35.219 | 3.328 | gradient 1 |  |
| 21 | -39.7446 | d21 | air |  |
| 22 | 161.2869 | 3.6 | gradient 2 |  |
| 23 | -99.5863 | 46.66435 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.80518 | -2.5398E-03 | 1.4022E-06 | 1.5275E-09 |
| 1 | 0.4861 | 1.82775 | -2.5398E-03 | 1.4022E-06 | 1.5275E-09 |
| 1 | 0.6563 | 1.79609 | -2.5398E-03 | 1.4022E-06 | 1.5275E-09 |
| 2 | 0.5876 | 1.48749 | 3.101E-04 | -2.9196E-07 | -3.7381E-10 |
| 2 | 0.4861 | 1.49229 | 3.101E-04 | -2.9196E-07 | -3.7381E-10 |
| 2 | 0.6563 | 1.48535 | 3.101E-04 | -2.9196E-07 | -3.7381E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 82.45 | mm | 0.33 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

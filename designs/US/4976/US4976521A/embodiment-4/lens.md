# Two-group zoom lens with gradient glass, embodiment 4

- lens: US4976521A/embodiment-4
- source: US4976521A
- example: Embodiment 4
- type: zoom lens
- elements: 4
- surfaces: sphere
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
| 1 | 12 | 2.6 | 18.5 | 10.51 | 15.786 | 21.7109 |
| 2 | 20.5 | not given | not given | 0.008 | 10.527 | 26.9689 |
| 3 | 36 | 4.8 | 6.5 | 0.018 | 0.935 | 36.5569 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.9034 | 2 | 1.92286/20.88 |  |
| 2 | -34.4191 | 0.1 | air |  |
| 3 | -321.5953 | 3.1608 | gradient 1 |  |
| 4 | -73.7884 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 36.8051 | 2.5655 | gradient 2 |  |
| 7 | 33.8037 | 2 | air |  |
| 8 | -10.5668 | 2.5424 | gradient 3 |  |
| 9 | -12.3179 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.56444 | 1.7906E-02 | 3.6336E-05 |
| 1 | 0.4861 | 1.5735 | 1.8354E-02 | 3.6336E-05 |
| 1 | 0.6563 | 1.56061 | 1.7715E-02 | 3.6336E-05 |
| 2 | 0.5876 | 1.80518 | -9.483E-03 | 7.8062E-06 |
| 2 | 0.4861 | 1.82775 | -9.5169E-03 | 7.8062E-06 |
| 2 | 0.6563 | 1.79609 | -9.4685E-03 | 7.8062E-06 |
| 3 | 0.5876 | 1.80518 | -4.8848E-03 | 6.9893E-06 |
| 3 | 0.4861 | 1.82775 | -4.9008E-03 | 6.9893E-06 |
| 3 | 0.6563 | 1.79609 | -4.8779E-03 | 6.9893E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.048 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 20.5 | mm | 0.082 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens with gradient glass, first group negative, embodiment 3

- lens: US5046833A/embodiment-3
- source: US5046833A
- example: Embodiment 3
- type: zoom lens
- elements: 9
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
- Stop: surface 11.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 28.98 | 3.6 | 37.75 | 53.96 | 1.8 | 14.966 | 36.2591 |
| 2 | 54.5 | not given | not given | 20.131 | 5.027 | 9.312 | 55.4468 |
| 3 | 101.33 | 4.8 | 11.7 | 1.2 | 12.358 | 3.6 | 76.3785 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.3661 | 2 | 1.77250/49.66 |  |
| 2 | 32.0255 | 7 | air |  |
| 3 | 936.7218 | 6 | 1.76180/27.11 |  |
| 4 | -61.9847 | 2 | 1.77250/49.66 |  |
| 5 | 64.6877 | d5 | air |  |
| 6 | 45.8395 | 16.4968 | 1.60311/60.70 |  |
| 7 | -29.507 | 1.8 | 1.78472/25.68 |  |
| 8 | -68.5169 | 0.2 | air |  |
| 9 | 27.8886 | 4.8634 | 1.60311/60.70 |  |
| 10 | -1774.3579 | d10 | air |  |
| 11 | infinity | 2.2 | air | stop |
| 12 | -141.8576 | 2.8 | 1.80518/25.43 |  |
| 13 | -44.4327 | 1.4 | 1.77250/49.66 |  |
| 14 | 37.6475 | d14 | air |  |
| 15 | -33.3118 | 4.3769 | gradient 1 |  |
| 16 | -74.6212 | d16 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.60311 | -1.8096E-03 | 4.6499E-06 |
| 1 | 0.4861 | 1.61002 | -1.8181E-03 | 4.7946E-06 |
| 1 | 0.6563 | 1.60008 | -1.806E-03 | 4.5879E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.98 | mm | 0.116 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 54.5 | mm | 0.218 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 101.33 | mm | 0.405 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the thickness of surface 4 as 0.2. With it the printed focal lengths do not
  follow. With 2.0 they do, so this is taken for a misprint and corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.

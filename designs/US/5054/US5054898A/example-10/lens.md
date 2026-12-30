# Fast video zoom lens with gradient glass, example 10

- lens: US5054898A/example-10
- source: US5054898A
- example: Example 10
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast zoom lens for a video camera, with a zoom range of 5.7. Three lenses, among them the
front lens, are made of gradient glass, whose index changes with the distance from the axis. The
table is scaled to a focal length of 100 at the wide end. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 100 | 1.22 | 8.2 | 259.87 | 38.29 |
| 2 | 280 | not given | 183.15 | 63.09 | 60.13 |
| 3 | 570 | 1.39 | 255.84 | 31.67 | 18.85 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 434.761 | 83.86 | gradient 1 |  |
| 2 | -9088.5 | d2 | air |  |
| 3 | 396.796 | 11.36 | 1.77250/49.6 |  |
| 4 | 152.011 | 52.05 | air |  |
| 5 | -227.683 | 51.36 | gradient 2 |  |
| 6 | -1408.086 | d6 | air |  |
| 7 | -280.345 | 11.36 | 1.69680/55.5 |  |
| 8 | 9149.898 | d8 | air |  |
| 9 | 602.178 | 47.73 | 1.71300/53.8 |  |
| 10 | -315.8 | 2.27 | air |  |
| 11 | infinity | 68.18 | 1.51633/64.1 |  |
| 12 | infinity | 54.54 | air |  |
| 13 | infinity | 23.3 | air | stop |
| 14 | 469.13 | 34.09 | 1.74400/44.7 |  |
| 15 | -2929.914 | 32.5 | air |  |
| 16 | -220.295 | 11.36 | 1.84666/23.9 |  |
| 17 | -638.878 | 1.7 | air |  |
| 18 | 300.275 | 44.32 | 1.69680/55.5 |  |
| 19 | -4212.391 | 129.66 | air |  |
| 20 | -1431.682 | 91.7 | gradient 3 |  |
| 21 | -333.645 | 22.73 | air |  |
| 22 | infinity | 62.5 | 1.51633/64.1 |  |
| 23 | infinity | 98.55124 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 |
|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7575 | -7.20092E-07 | -6.47996E-13 | 3.98843E-17 | -7.75135E-22 | 7.75472E-27 |
| 1 | 0.4358 | 1.77427 | -5.29489E-07 | -5.84287E-13 | 4.24143E-16 | -1.43444E-20 | 2.33425E-25 |
| 2 | 0.5876 | 1.73381 | 9.90755E-06 | -3.83661E-10 | 1.26739E-14 | -1.80757E-19 | 3.76775E-24 |
| 2 | 0.4358 | 1.76756 | 8.66688E-06 | -3.33356E-10 | 2.09077E-14 | -3.522E-18 | 2.82225E-22 |
| 3 | 0.5876 | 1.85 | -6.97515E-06 | 2.84305E-10 | 3.33926E-16 | 0 | 0 |
| 3 | 0.4358 | 1.87435 | -6.71061E-06 | 2.94303E-10 | 1.18218E-16 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 280 | mm | 1.12 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 570 | mm | 2.28 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints 2ω = 64° - 9.1°. The two angles do not belong to the same image size, so they
  are left out.
- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.

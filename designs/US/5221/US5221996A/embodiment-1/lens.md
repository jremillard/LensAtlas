# Video zoom lens with gradient glass in the rear group, embodiment 1

- lens: US5221996A/embodiment-1
- source: US5221996A
- example: Embodiment 1
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a video camera with four groups. The last positive lens (in embodiment 2 also the
lens behind the stop) is made of gradient glass. From Olympus.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 2.7 | 22.15 | 1 | 0.85 | 12.7 | 0.0384319 |
| 2 | 16.4 | 2.7 | not given | 7.46 | 1.78 | 5.31 | 0.0642035 |
| 3 | 26.2 | 2.7 | 9.1 | 12.74 | 0.81 | 1 | 0.0378592 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.98 | 1.5 | 1.84666/23.8 |  |
| 2 | 16.51 | 0.3 | air |  |
| 3 | 17.82 | 4.7 | 1.72916/54.7 |  |
| 4 | infinity | d4 | air |  |
| 5 | 37.7 | 0.9 | 1.6968/56.5 |  |
| 6 | 8.99 | 2.6 | air |  |
| 7 | -13.89 | 0.8 | 1.617/62.8 |  |
| 8 | 52.3 | d8 | air |  |
| 9 | 26.9 | 1.7 | 1.84666/23.8 |  |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 1.8 | air | stop |
| 12 | 15 | 2 | 1.883/40.8 |  |
| 13 | -1860 | 3.3 | air |  |
| 14 | -9.87 | 1.3 | 1.80518/25.4 |  |
| 15 | 11.16 | 4.3 | 1.60562/43.7 |  |
| 16 | -10.17 | 0.2 | air |  |
| 17 | 26.02 | 2.5 | gradient 1 |  |
| 18 | -24.64 | 10.6 | air |  |
| 19 | infinity | 1 | 1.51633/64.2 |  |
| 20 | infinity | 4.8 | 1.54771/62.8 |  |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 0.7 | 1.51633/64.2 |  |
| 23 | infinity | 0.3 | air |  |
| 24 | infinity | 0.6 | 1.48749/70.2 |  |
| 25 | infinity | d25 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 | N6 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.59468 | -5.67564472416E-04 | -4.09855098829E-06 | 2.408215799572E-07 | -8.454354863131E-09 | -2.390054388953E-12 | -4.076343286709E-14 |
| 1 | 0.4861 | 1.60409 | -5.753731723315E-04 | -4.155034791158E-06 | 2.441467023375E-07 | -8.571297502157E-09 | -2.442042898126E-12 | -4.165784427758E-14 |
| 1 | 0.6563 | 1.59055 | -5.607180301525E-04 | -4.049081177002E-06 | 2.379124584065E-07 | -8.352169290706E-09 | -2.338741350524E-12 | -3.988001310096E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.1 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 16.4 | mm | 0.1 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 26.2 | mm | 0.1 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the gradient glass as n^2 = n0^2 [1 - (gr)^2 + h4 (gr)^4 + h6 (gr)^6 + h8
  (gr)^8]. The coefficients here are the series of n itself, calculated from it.
- The focal lengths of the table are up to 0.09 mm longer than the printed ones. The middle position
  differs most. The tolerance of the expected values allows for this.
- The table was read by an AI from the text of the patent and traced before it was taken.

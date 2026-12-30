# Telephoto zoom lens with four gradient-glass lenses, embodiment 4

- lens: US5117308A/embodiment-4
- source: US5117308A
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

A telephoto zoom lens for the 35 mm format. Its rear group is made of two cemented pairs of gradient
glass. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 14.
- Aperture: see the table.
- Field: image heights up to 21.6.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d13 | d20 |
|---|---|---|---|---|---|---|
| 1 | 73.45 | 2.8 | 8.765 | 32.712 | 5.118 | 47.6763 |
| 2 | 100 | 2.8 | 23.818 | 20.265 | 2.512 | 47.6514 |
| 3 | 138.3 | 2.8 | 35.667 | 1.529 | 9.399 | 47.6063 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.282 | 5.77 | 1.62041/60.27 |  |
| 2 | -354.586 | 0.34 | air |  |
| 3 | 110.64 | 6.07 | 1.62041/60.27 |  |
| 4 | -277.464 | 3.78 | 1.75520/27.51 |  |
| 5 | 187.233 | d5 | air |  |
| 6 | -158.128 | 2.1 | 1.50378/66.81 |  |
| 7 | 48.31 | 5.77 | air |  |
| 8 | -62.311 | 2.1 | 1.48749/70.15 |  |
| 9 | 47.354 | 3.78 | 1.80518/25.43 |  |
| 10 | 118.995 | d10 | air |  |
| 11 | 89.142 | 2.89 | 1.84666/23.88 |  |
| 12 | 56.4 | 5.27 | 1.57135/52.92 |  |
| 13 | -217.45 | d13 | air |  |
| 14 | infinity | 1.2 | air | stop |
| 15 | 65.1424 | 18.2348 | gradient 1 |  |
| 16 | 131.0159 | 9.496 | gradient 2 |  |
| 17 | 402.3354 | 10.4179 | air |  |
| 18 | -400.103 | 14.0158 | gradient 3 |  |
| 19 | -162.8357 | 18.2796 | gradient 4 |  |
| 20 | -339.5661 | d20 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.74 | -2.7462E-04 | -5.706E-08 | 1.4334E-10 |
| 1 | 0.4861 | 1.75652 | -2.853E-04 | -5.706E-08 | 1.4334E-10 |
| 1 | 0.6563 | 1.73318 | -2.7005E-04 | -5.706E-08 | 1.4334E-10 |
| 2 | 0.5876 | 1.69895 | 5.1764E-04 | -1.952E-07 | -8.9266E-10 |
| 2 | 0.4861 | 1.71543 | 5.5514E-04 | -1.952E-07 | -8.9266E-10 |
| 2 | 0.6563 | 1.69223 | 5.0157E-04 | -1.952E-07 | -8.9266E-10 |
| 3 | 0.5876 | 1.69895 | 3.0324E-04 | 7.583E-07 | 1.2397E-09 |
| 3 | 0.4861 | 1.71543 | 3.2383E-04 | 7.583E-07 | 1.2397E-09 |
| 3 | 0.6563 | 1.69223 | 2.9442E-04 | 7.583E-07 | 1.2397E-09 |
| 4 | 0.5876 | 1.74 | -3.0505E-04 | -2.2875E-07 | -1.5375E-10 |
| 4 | 0.4861 | 1.75652 | -3.1839E-04 | -2.2875E-07 | -1.5375E-10 |
| 4 | 0.6563 | 1.73318 | -2.9933E-04 | -2.2875E-07 | -1.5375E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 73.45 | mm | 0.294 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 138.3 | mm | 0.553 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

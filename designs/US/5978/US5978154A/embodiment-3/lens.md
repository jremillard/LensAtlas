# Compact camera zoom of gradient glass lenses, 29-78 mm, embodiment 3

- lens: US5978154A/embodiment-3
- source: US5978154A
- example: Embodiment 3
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact camera with very few lenses. The index of the glass changes with the
distance from the axis, which replaces further lenses that would correct the color errors. From
Minolta.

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
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876, 0.6563 and 0.4861 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d9 |
|---|---|---|---|---|---|---|
| 1 | 29 | 4.1 | 37.85 | 39.233 | 1.002 | 41.0878 |
| 2 | 47.7 | 5.1 | 24.2 | 16.495 | 4.995 | 50.9907 |
| 3 | 78 | 5.8 | 15.3 | 2.797 | 9.98 | 68.5139 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.716 | 1.2 | 1.77551/37.90 |  |
| 2 | 16.467 | 10.42 | air |  |
| 3 | 47.393 | 3 | 1.71300/53.93 |  |
| 4 | 24.89 | 0.56 | air |  |
| 5 | 29.226 | 5 | 1.67339/29.25 |  |
| 6 | 83.223 | d6 | air | asphere |
| 7 | 17.318 | 18.49 | gradient 1 | asphere |
| 8 | 48.398 | d8 | air | asphere |
| 9 | infinity | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.7931811E-05 | 6.7609958E-08 | -1.194582E-09 | 6.4810612E-12 | -1.5077086E-14 |
| 7 | 0 | -4.3588019E-06 | 4.0358792E-09 | 1.0445277E-09 | 4.5257817E-12 | -3.7698794E-14 |
| 8 | 0 | 6.9837373E-05 | 3.4364995E-07 | -6.1219902E-09 | 6.4103407E-11 | -2.810078E-13 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.71736 | 1.5610612E-04 | 1.5463205E-07 | -2.9324136E-09 | 2.2095027E-10 |
| 1 | 0.6563 | 1.71028 | 1.4655336E-04 | 1.1166026E-07 | -2.7000653E-09 | 2.1667925E-10 |
| 1 | 0.4861 | 1.73466 | 1.8104845E-04 | 2.140216E-07 | -2.757869E-09 | 2.2786648E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | heading of the table |
| f_2 | focal length | position 2 | 47.7 | mm | 0.191 | printed | heading of the table |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

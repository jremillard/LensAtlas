# Projection television lens with 9 lenses, for several screen sizes, f = 138.81 mm

- lens: US5367405A/embodiment-2
- source: US5367405A
- example: embodiment 2 (Tables 4, 5, 6), in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a projection television, by Fuji Photo Optical. It throws the picture of a small, very
bright picture tube onto a large screen; a set has three of them, for red, green and blue. Glass
lenses in the middle group carry most of the power, plastic lenses with aspheric surfaces correct
the picture. Three groups move by different amounts when the size of the picture changes. The table
runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | magnification | d2 | d11 | d13 |
|---|---|---|---|---|---|
| 1 | 3351 | -0.044 | 22.67 | 42.33 | 21.64 |
| 2 | 8542.5 | -0.017 | 22.31 | 44.53 | 16.19 |
| 3 | 1716.3 | -0.088 | 23.2 | 38.14 | 31.03 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 288.62 | 9 | 1.4935 / 57.8 | asphere |
| 2 | infinity | d2 | air | asphere |
| 3 | -103.01 | 8 | 1.4935 / 57.8 | asphere |
| 4 | -148.37 | 18.42 | air | asphere |
| 5 | 154.26 | 32.5 | 1.5914 / 61.3 |  |
| 6 | -173.26 | 6 | 1.8126 / 25.5 |  |
| 7 | infinity | 0.9 | air |  |
| 8 | 1629.2 | 12.26 | 1.5914 / 61.3 |  |
| 9 | -250.99 | 1 | air |  |
| 10 | 156.13 | 14.5 | 1.4935 / 57.8 |  |
| 11 | 2439.2 | d11 | air |  |
| 12 | 2986.5 | 6 | 1.4935 / 57.8 | asphere |
| 13 | 797.35 | d13 | air | asphere |
| 14 | -162.39 | 6 | 1.4935 / 57.8 | asphere |
| 15 | -137.47 | 21.81 | air | asphere |
| 16 | -61.96 | 4 | 1.4935 / 57.8 | asphere |
| 17 | -157.5 | 8 | 1.4335 / 60.2 | cooling liquid |
| 18 | infinity | 6.5 | 1.571 | tube glass |
| 19 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.01588 | -4.078E-07 | 1.892E-11 | -7.2468E-15 | 6.952E-19 |
| 2 | 0 | -2.0298E-07 | 8.163E-11 | -8.227E-15 | 3.8429E-20 |
| 3 | 0 | 1.3638E-06 | -1.2895E-10 | 1.5985E-14 | -3.1051E-19 |
| 4 | 0 | 1.0636E-06 | -1.7036E-10 | 1.6651E-14 | 3.3942E-19 |
| 12 | 0 | 5.2807E-08 | -1.9257E-11 | -8.1485E-15 | -4.4677E-19 |
| 13 | 0 | 2.7273E-07 | -4.2436E-11 | 6.745E-15 | -2.9272E-18 |
| 14 | 0 | -8.833E-07 | 1.1959E-10 | -2.0161E-15 | 1.0666E-18 |
| 15 | 0 | -8.8643E-07 | 3.0367E-11 | 4.3705E-14 | -1.2237E-17 |
| 16 | 0 | -3.1512E-07 | 7.5582E-11 | 3.762E-14 | -1.0525E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 138.81 | mm | 0.555 | printed | text, embodiment 2 |
| magnification_1 | magnification, position 1 | 1 | -0.044 |  | 0.0005 | printed | Table 5 in text.md |
| bf_1 | paraxial image, from the phosphor (last surface), position 1 | 1 | 0 | mm | 0.08 | printed | Table 4 in text.md |
| magnification_2 | magnification, position 2 | 2 | -0.017 |  | 6.8e-05 | printed | Table 5 in text.md |
| bf_2 | paraxial image, from the phosphor (last surface), position 2 | 2 | 0 | mm | 0.13 | printed | Table 4 in text.md |
| magnification_3 | magnification, position 3 | 3 | -0.088 |  | 0.000352 | printed | Table 5 in text.md |
| bf_3 | paraxial image, from the phosphor (last surface), position 3 | 3 | 0 | mm | 0.63 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed value k of the aspheres is 1 for a surface that is a sphere at its core, so it is 1 +
  K. K = k - 1 is given here.
- The screen distance is printed only for the first position. In the others it is calculated from
  the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.

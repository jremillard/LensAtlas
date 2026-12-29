# Projection television lens with 10 lenses, for several screen sizes, f = 133.35 mm

- lens: US5367405A/embodiment-3
- source: US5367405A
- example: embodiment 3 (Tables 7, 8, 9), in text.md
- type: projection lens
- elements: 10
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

| position | object distance | magnification | d2 | d13 | d15 |
|---|---|---|---|---|---|
| 1 | 3275 | -0.043 | 19.01 | 20.03 | 17.81 |
| 2 | 8199.1 | -0.017 | 18.73 | 22.12 | 12.92 |
| 3 | 1678.7 | -0.086 | 19.25 | 17.18 | 25.41 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 201.41 | 9 | 1.4922 / 57.8 | asphere |
| 2 | 2800.2 | d2 | air | asphere |
| 3 | -107.2 | 8 | 1.4922 / 57.8 | asphere |
| 4 | -157.22 | 0.5 | air | asphere |
| 5 | 700.03 | 6 | 1.6241 / 36.4 |  |
| 6 | 278.34 | 21.58 | air |  |
| 7 | 121.22 | 36.41 | 1.5914 / 61.3 |  |
| 8 | -182.59 | 6 | 1.8126 / 25.5 |  |
| 9 | -4984.4 | 0.9 | air |  |
| 10 | 141.5 | 15.49 | 1.5914 / 61.3 |  |
| 11 | 2555.6 | 1 | air |  |
| 12 | 268.54 | 10.05 | 1.4922 / 57.8 |  |
| 13 | infinity | d13 | air |  |
| 14 | -7823.1 | 6 | 1.4922 / 57.8 | asphere |
| 15 | 1269.4 | d15 | air | asphere |
| 16 | 861.06 | 6 | 1.4922 / 57.8 | asphere |
| 17 | 746.13 | 36.89 | air | asphere |
| 18 | -58.086 | 4 | 1.4922 / 57.8 | asphere |
| 19 | -63.635 | 8 | 1.4447 / 60.2 | cooling liquid |
| 20 | infinity | 6.5 | 1.5713 | tube glass |
| 21 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.9602E-07 | -1.9292E-11 | -4.0466E-15 | 8.8136E-19 |
| 2 | 0 | -1.1035E-07 | 3.246E-11 | -4.6651E-16 | 1.8105E-19 |
| 3 | 0 | 1.2609E-06 | -1.4992E-10 | 1.9801E-14 | -3.8291E-19 |
| 4 | 0 | 9.7736E-07 | -1.8179E-10 | 1.483E-14 | 4.9897E-19 |
| 14 | 0 | 5.3436E-07 | -5.4461E-11 | -8.7274E-15 | -4.5432E-19 |
| 15 | 0 | 8.045E-07 | -3.9599E-11 | 6.4848E-15 | -2.9288E-18 |
| 16 | 0 | -7.3327E-07 | 1.3672E-10 | -1.4779E-15 | 1.0596E-18 |
| 17 | 0 | -4.9779E-07 | 6.3455E-11 | 4.3503E-14 | -1.2229E-17 |
| 18 | 0 | 7.4894E-08 | 7.4215E-11 | 3.7655E-14 | -1.0526E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 133.35 | mm | 0.533 | printed | text, embodiment 3 |
| magnification_1 | magnification, position 1 | 1 | -0.043 |  | 0.0005 | printed | Table 8 in text.md |
| bf_1 | paraxial image, from the phosphor (last surface), position 1 | 1 | 0 | mm | 0.21 | printed | Table 7 in text.md |
| magnification_2 | magnification, position 2 | 2 | -0.017 |  | 6.8e-05 | printed | Table 8 in text.md |
| bf_2 | paraxial image, from the phosphor (last surface), position 2 | 2 | 0 | mm | 0.26 | printed | Table 7 in text.md |
| magnification_3 | magnification, position 3 | 3 | -0.086 |  | 0.000344 | printed | Table 8 in text.md |
| bf_3 | paraxial image, from the phosphor (last surface), position 3 | 3 | 0 | mm | 0.71 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius r15 is printed as -1269.4. With this value the focal length is 123.7 mm. With +1269.4
  it is 133.34 mm, as printed, and the picture is sharp in all three positions. So the plus sign is
  used.
- The printed value k of the aspheres is 1 for a surface that is a sphere at its core, so it is 1 +
  K. K = k - 1 is given here.
- The screen distance is printed only for the first position. In the others it is calculated from
  the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.

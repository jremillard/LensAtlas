# Projection television lens with 9 lenses, for several screen sizes, f = 138.71 mm

- lens: US5367405A/embodiment-1
- source: US5367405A
- example: embodiment 1 (Tables 1, 2, 3), in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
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
| 1 | 3354 | -0.044 | 23.99 | 32.17 | 17.86 |
| 2 | 8553.7 | -0.017 | 23.76 | 34.14 | 12.28 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 268.6 | 9 | 1.4935 / 57.8 | asphere |
| 2 | 2802.7 | d2 | air | asphere |
| 3 | -103.01 | 8 | 1.4935 / 57.8 | asphere |
| 4 | -148.37 | 17.1 | air | asphere |
| 5 | 162.42 | 31.48 | 1.5914 / 61.3 |  |
| 6 | -175.57 | 6 | 1.8126 / 25.5 |  |
| 7 | infinity | 0.9 | air |  |
| 8 | 296.5 | 12.23 | 1.5914 / 61.3 |  |
| 9 | -816.18 | 1 | air |  |
| 10 | 156.13 | 14.5 | 1.4935 / 57.8 |  |
| 11 | 2439.2 | d11 | air |  |
| 12 | 2986.5 | 6 | 1.4935 / 57.8 | asphere |
| 13 | 797.35 | d13 | air | asphere |
| 14 | 1094.7 | 6 | 1.4935 / 57.8 | asphere |
| 15 | -1595.2 | 36.81 | air | asphere |
| 16 | -60.493 | 4 | 1.4935 / 57.8 | asphere |
| 17 | -155.54 | 8 | 1.4335 / 60.2 | cooling liquid |
| 18 | infinity | 6.5 | 1.5710 | tube glass |
| 19 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.01526 | -3.9373E-07 | 2.0335E-11 | -7.1896E-15 | 6.998E-19 |
| 2 | 0 | -1.8762E-07 | 8.6018E-11 | -8.6059E-15 | 2.4086E-20 |
| 3 | 0 | 1.4514E-06 | -1.3853E-10 | 1.6091E-14 | -3.0777E-19 |
| 4 | 0 | 1.0968E-06 | -1.7785E-10 | 1.6292E-14 | 3.3373E-19 |
| 12 | 0 | 4.6467E-07 | -3.0623E-11 | -8.4663E-15 | -4.5056E-19 |
| 13 | 0 | 6.866E-07 | -3.3349E-11 | 6.945E-15 | -2.9246E-18 |
| 14 | 0 | -6.5295E-07 | 1.3049E-10 | -1.9776E-15 | 1.0655E-18 |
| 15 | 0 | -6.2223E-07 | 2.0188E-11 | 4.361E-14 | -1.2237E-17 |
| 16 | 0 | -2.1305E-07 | 8.0566E-11 | 3.7669E-14 | -1.0525E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 138.71 | mm | 0.555 | printed | text, embodiment 1 |
| magnification_1 | magnification, position 1 | 1 | -0.044 |  | 0.0005 | printed | Table 2 in text.md |
| bf_1 | paraxial image, from the phosphor (last surface), position 1 | 1 | 0 | mm | 0.12 | printed | Table 1 in text.md |
| magnification_2 | magnification, position 2 | 2 | -0.017 |  | 6.8e-05 | printed | Table 2 in text.md |
| bf_2 | paraxial image, from the phosphor (last surface), position 2 | 2 | 0 | mm | 0.14 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius r14 is garbled in the text ("e94.7"). With 1094.7 the focal length, the magnification
  and the image all come out as printed, so 1094.7 is used.
- For the magnification -1/0.088 the table prints d11 = 35.19. With it the picture lies 3 mm in
  front of the tube face; with about 32 it would fit. The digits are not certain, so this position
  is left out.
- The printed value k of the aspheres is 1 for a surface that is a sphere at its core, so it is 1 +
  K. K = k - 1 is given here.
- The screen distance is printed only for the first position. In the others it is calculated from
  the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.

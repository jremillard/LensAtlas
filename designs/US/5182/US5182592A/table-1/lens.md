# Zoom viewfinder with three lenses, angular magnification 0.35 to 0.75

- lens: US5182592A/table-1
- source: US5182592A
- example: Table 1, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 12
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Eastman Kodak for a compact camera with a zoom lens. It has only three plastic
lenses. A small upside-down picture is formed between four mirrors, which turn it upright; the
mirrors are left out here, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.351 | 16.5 | 32.816 |
| 2 | 0.39 | 14.851 | 33.581 |
| 3 | 0.43 | 13.476 | 34.363 |
| 4 | 0.47 | 12.333 | 35.147 |
| 5 | 0.486 | 11.929 | 35.46 |
| 6 | 0.51 | 11.372 | 35.928 |
| 7 | 0.55 | 10.548 | 36.712 |
| 8 | 0.59 | 9.84 | 37.491 |
| 9 | 0.63 | 9.218 | 38.275 |
| 10 | 0.67 | 8.672 | 39.057 |
| 11 | 0.71 | 8.187 | 39.839 |
| 12 | 0.752 | 7.767 | 40.814 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -85.988 | 1 | 1.4918 / 57.4 |  |
| 2 | 4.933 | d2 | air | asphere |
| 3 | 13.759 | 2.5 | 1.4918 / 57.4 |  |
| 4 | -7.959 | d4 | air | asphere |
| 5 | 25.24 | 3 | 1.4918 / 57.4 | asphere |
| 6 | -12.443 | 22.39 | air |  |
| 7 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.3882E-03 | 1.5508E-05 | -9.333E-06 | 4.2796E-07 | 6.9955E-08 | 5.6732E-09 |
| 4 | 0 | 8.6265E-04 | -1.3786E-04 | 2.175E-05 | -1.0064E-06 | -5.6207E-08 | 4.3911E-09 |
| 5 | 0 | -7.1589E-05 | -3.226E-06 | 1.5573E-08 | 1.5367E-09 | 5.6142E-12 | -8.8297E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.351 |  | 0.0088 | printed | Table 3 |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.39 |  | 0.0098 | printed | Table 3 |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.43 |  | 0.0108 | printed | Table 3 |
| gamma_4 | angular magnification, absolute value | position 4, small angles, seen from the pupil of the eye | 0.47 |  | 0.0118 | printed | Table 3 |
| gamma_5 | angular magnification, absolute value | position 5, small angles, seen from the pupil of the eye | 0.486 |  | 0.0122 | printed | Table 3 |
| gamma_6 | angular magnification, absolute value | position 6, small angles, seen from the pupil of the eye | 0.51 |  | 0.0128 | printed | Table 3 |
| gamma_7 | angular magnification, absolute value | position 7, small angles, seen from the pupil of the eye | 0.55 |  | 0.0138 | printed | Table 3 |
| gamma_8 | angular magnification, absolute value | position 8, small angles, seen from the pupil of the eye | 0.59 |  | 0.0147 | printed | Table 3 |
| gamma_9 | angular magnification, absolute value | position 9, small angles, seen from the pupil of the eye | 0.63 |  | 0.0158 | printed | Table 3 |
| gamma_10 | angular magnification, absolute value | position 10, small angles, seen from the pupil of the eye | 0.67 |  | 0.0168 | printed | Table 3 |
| gamma_11 | angular magnification, absolute value | position 11, small angles, seen from the pupil of the eye | 0.71 |  | 0.0177 | printed | Table 3 |
| gamma_12 | angular magnification, absolute value | position 12, small angles, seen from the pupil of the eye | 0.752 |  | 0.0188 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space d4 passes over four mirrors. Table 3 prints only the part of it that changes, 2.626 to
  10.624, and the constant part is not given. 30.19 is added here: then the light leaves with -0.5
  dioptres at every position, and the twelve printed magnifications follow within 0.4 percent.
- The second row of table 3 prints 2.391 for Z2. All other rows fit a smooth curve that needs 3.391
  there, so 3.391 is taken.
- The material is named "acrylic" only. The usual index of PMMA, 1.4918, is taken.
- The conic constants are not printed for this embodiment and are taken as 0. The formula has a
  letter for them.
- Magnification and spaces were tested on the axis and up to 15 degrees off it.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom viewfinder, table 2, magnification 0.44 to 1

- lens: US6011648A/table-2
- source: US6011648A
- example: Table 2 (example 1), in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 2
- object: infinity
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom viewfinder with a real picture by Minolta, from the patent "Optical system having an
optical element made of resin". The prisms that turn the picture upright are listed as plane
blocks of plastic, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), judged by the values of the plastics. The patent does
  not say it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.44 | 12.12 | 0.777 |
| 2 | 1 | 1.92 | 9.33 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.139 | 1 | 1.62627 / 24.01 | element 1 |
| 2 | 20.26 | d2 | air |  |
| 3 | 11.362 | 2.8 | 1.49329 / 57.82 | element 2 |
| 4 | -9.727 | d4 | air |  |
| 5 | 40 | 16 | 1.58752 / 30.36 | field lens and prism, unfolded, element 3 |
| 6 | infinity | 3 | air |  |
| 7 | 17.489 | 23.373 | 1.58752 / 30.36 | prism, unfolded, element 4 |
| 8 | infinity | 2 | air |  |
| 9 | 19.205 | 3 | 1.49329 / 57.82 | element 5 |
| 10 | -15.959 | 15 | air |  |
| 11 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -6.230000E-04 | -2.400000E-06 |
| 2 | 0 | -7.000000E-04 | 2.800000E-06 |
| 3 | 0 | -5.130000E-04 | 1.000000E-06 |
| 9 | 0 | -1.050000E-04 | 2.000000E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.44 |  | 0.022 | printed | text, data of the example |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 1 |  | 0.022 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is printed for an object at 3 m. For a far object, as compared here, the table
  gives about 2 percent less.
- The space d4 is printed for the short setting only (0.777), but the second lens must move too:
  with 0.777 the light would leave with -15 to -17 dioptres at the long setting. 9.33 is
  calculated so that the light leaves with -1 dioptre, as at the short setting. The magnification
  then becomes 1.00, as printed, which confirms it.
- The indices are not at the d line: polycarbonate is listed as 1.58752 and acrylic as 1.49329,
  their values at the e line (546.1 nm).
- The distance of the eye is not printed; 15 mm is assumed. No expected value depends on it.
- The table was read by an AI from the text of the patent and traced before it was taken.

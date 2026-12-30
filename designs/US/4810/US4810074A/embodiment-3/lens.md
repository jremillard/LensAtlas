# Camera lens, 4 elements, 100 mm, f/2.6

- lens: US4810074A/embodiment-3
- source: US4810074A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.6
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
4 elements and one aspheric surface. The focal length is 100 mm at f/2.6, with a half field of 31.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.78 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.829 | 11.94 | 1.6968 / 56.47 | element 1 |
| 2 | 86.389 | 3.89 | air |  |
| 3 | -108.333 | 2.78 | 1.5927 / 35.3 | element 2 |
| 4 | 30.729 | 4.72 | air |  |
| 5 | 65.637 | 10.56 | 1.7545 / 51.57 | element 3 |
| 6 | -51.518 | 0.28 | air |  |
| 7 | -74.805 | 4.44 | 1.4914 / 57.82 | element 4, asphere |
| 8 | -5624.9 | 75.815761 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -9.6162E-07 | 2.6364E-10 | 4.9746E-12 | 1.465E-17 | 9.843E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Asphere: some exponents of the coefficients stand on a line of their own in the text. They were
  put back so that the coefficients give the deviations d(h) which the patent prints.
- **Corrected misprint:** the aspheric term A8 of surface 7 is 4.9746E-12, not -4.9746E-12; the
  patent prints -0.49746 x 10^-11, and the minus sign is wrong. The patent also prints how far the
  surface departs from a sphere at five heights: 0.0170 at 12 mm and 0.0334 at 15.1 mm. With the
  plus sign the terms give 0.0170 and 0.0334, as printed; with the minus sign 0.0213 and 0.0603.

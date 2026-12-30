# Projection lens, 6 elements, 6.4 mm, f/3

- lens: US7885009B2/example-16
- source: US7885009B2
- example: Table 16 in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.4
- f_number: 3
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 6 elements and 4 aspheric surfaces. The focal length is 6.4 mm at f/3, with a half field of 36.5
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 712 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.724 | 1 | 1.5891 / 61.1 | element 1 |
| 2 | 5.922 | 2.946 | air |  |
| 3 | 60.287 | 1 | 1.8061 / 40.9 | element 2, asphere |
| 4 | 7.405 | 3.436 | air | asphere |
| 5 | 14.999 | 4.679 | 1.62 / 36.3 | element 3 |
| 6 | -8.793 | 1.212 | air |  |
| 7 | infinity | 6.753 | air | stop |
| 8 | 34.598 | 1.006 | 1.8467 / 23.8 | element 4 |
| 9 | 7.125 | 7.014 | 1.497 / 81.5 | element 5 |
| 10 | -8.624 | 0.2 | air |  |
| 11 | 39.485 | 2.646 | 1.8061 / 40.9 | element 6, asphere |
| 12 | -71.592 | 0.944 | air | asphere |
| 13 | infinity | 13.6 | 1.5163 / 64.1 | glass block or cover glass |
| 14 | infinity | 0.0174486 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -4382.0041 | 1.374E-02 | -4.2667E-03 | 1.7178E-03 | 5.1697E-06 | -5.6601E-05 | -6.366E-06 | 3.7446E-07 | -1.1938E-07 | -6.4456E-08 | 3.0639E-08 | 2.3035E-08 | -4.8784E-09 | 1.5632E-11 | 0 | -2.4726E-24 | -5.2902E-26 | -9.8365E-28 | -9.8365E-30 |
| 4 | -7.5033 | 1.5023E-02 | -6.1064E-03 | 3.3714E-03 | 2.4609E-04 | -1.0935E-04 | -6.0411E-05 | -1.0029E-05 | 3.525E-06 | 1.8579E-06 | 7.731E-08 | -2.2504E-07 | 3.1866E-08 | 1.3191E-10 | -1.0634E-23 | -5.2902E-24 | -1.0373E-25 | -9.8365E-28 | -9.8365E-30 |
| 11 | -219.0914 | -5.9354E-04 | 3.3178E-04 | -2.3141E-04 | 2.1536E-05 | -9.4797E-07 | -9.9913E-08 | 6.1194E-08 | 1.5727E-08 | -6.9289E-10 | -8.2852E-10 | -2.2182E-10 | -8.2158E-12 | 6.8343E-12 | 1.9891E-12 | -2.7372E-13 | -5.92E-26 | -2.9846E-28 | -1.0373E-29 |
| 12 | -885.7652 | -8.7947E-04 | -3.8181E-04 | -7.6683E-05 | -4.117E-06 | 3.7916E-06 | 3.5196E-07 | -4.6215E-08 | -1.826E-08 | -2.0656E-09 | 8.7341E-11 | 5.385E-11 | 8.1216E-12 | -1.9018E-14 | -1.2708E-13 | -7.8064E-16 | -5.92E-26 | -2.841E-28 | 6.7005E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.4 | mm | 0.0256 | printed | Table 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls surface 7 a mask. It limits the light, so it is used as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

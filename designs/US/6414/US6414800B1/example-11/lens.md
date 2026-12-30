# Zoom lens for video cameras, 13 elements, 1 to 7.81 mm, f/2.85 to 2.91

- lens: US6414800B1/example-11
- source: US6414800B1
- example: Numerical example 11, in text.md
- type: zoom lens for video cameras
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.81
- f_number: 2.85 to 2.91
- half_field_deg: 29.5 to 4.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras by Canon Kabushiki Kaisha from the patent "Variable magnification
optical system and camera having the same". It has 13 elements and 1 aspheric surface. The focal
length is 1 to 7.81 mm at f/2.85 to 2.91, with a half field of 29.5 to 4.15 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.85 | 29.5 | 0.14 | 2.14 | 1.56 | 0.6760445 |
| 2 | 3.82 | not given | not given | 2.71 | 0.68 | 1.26 | 0.976469 |
| 3 | 7.81 | 2.91 | 4.15 | 3.43 | 0.27 | 1.82 | 0.4133355 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.527 | 0.24 | 1.84666 / 23.8 | element 1 |
| 2 | 4.166 | 1.07 | 1.496999 / 81.5 | element 2 |
| 3 | -64.853 | 0.03 | air |  |
| 4 | 3.788 | 0.63 | 1.696797 / 55.5 | element 3 |
| 5 | 10.499 | d5 | air |  |
| 6 | 8.951 | 0.12 | 1.804 / 46.6 | element 4 |
| 7 | 0.883 | 0.37 | air |  |
| 8 | -3.564 | 0.11 | 1.761821 / 26.5 | element 5 |
| 9 | 2.669 | 0.09 | air |  |
| 10 | 1.834 | 0.36 | 1.84666 / 23.8 | element 6 |
| 11 | -2.415 | 0.1 | 1.772499 / 49.6 | element 7 |
| 12 | 8.048 | d12 | air |  |
| 13 | infinity | 0.25 | air | stop |
| 14 | 2.836 | 0.31 | 1.583126 / 59.4 | element 8, asphere |
| 15 | 8.475 | 0.17 | air |  |
| 16 | 59.197 | 0.12 | 1.761821 / 26.5 | element 9 |
| 17 | 3.125 | 0.04 | air |  |
| 18 | 2.844 | 0.39 | 1.48749 / 70.2 | element 10 |
| 19 | -1.93 | 0.29 | air |  |
| 20 | infinity | d20 | air | fixed stop |
| 21 | 7.1 | 0.37 | 1.603112 / 60.6 | element 11 |
| 22 | -4.356 | 0.03 | air |  |
| 23 | 2.292 | 0.49 | 1.48749 / 70.2 | element 12 |
| 24 | -4.041 | 0.1 | 1.84666 / 23.8 | element 13 |
| 25 | 12.432 | 0.51 | air |  |
| 26 | infinity | 0.58 | 1.51633 / 64.1 | glass block |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -4.97271 | -9.62198E-03 | -2.42223E-02 | 6.94986E-02 | -8.29702E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.0085 | printed | Numerical example 11, in text.md |
| f_2 | focal length | position 2 | 3.82 | mm | 0.0085 | printed | Numerical example 11, in text.md |
| f_3 | focal length | position 3 | 7.81 | mm | 0.0085 | printed | Numerical example 11, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales the lens to a focal length of 1 at the wide end. The lengths are relative, not
  mm.
- **Misprint corrected:** conic constant of surface 14 from -4.97271e+01 to -4.97271e+00. As
  printed, the axis rays at f/2.85 miss each other by 0.46 of the focal length, corrected by 0.003.
- The table was read by an AI from the text of the patent and traced before it was taken.

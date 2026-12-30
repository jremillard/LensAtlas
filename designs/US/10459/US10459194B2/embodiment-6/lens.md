# Infrared projection lens, 4 elements, 4.5 mm, f/2.8

- lens: US10459194B2/embodiment-6
- source: US10459194B2
- example: Embodiment 6, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.5
- f_number: 2.8
- half_field_deg: 6.4
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Four-piece infrared single
wavelength projection lens system". It has 4 elements with 8 aspheric surfaces. The focal length is
4.5 mm at f/2.8, with a half field of 6.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 um, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.335 | air |  |
| 2 | infinity | -0.335 | air | stop |
| 3 | 1.01 | 0.518 | 1.6809 / 53.2 | asphere |
| 4 | 1.733 | 0.03 | air | asphere |
| 5 | 1.663 | 0.346 | 1.6112 / 24.0 | asphere |
| 6 | 4.872 | 0.623 | air | asphere |
| 7 | -0.76 | 0.256 | 1.6112 / 24.0 | asphere |
| 8 | 0.821 | 0.451 | air | asphere |
| 9 | -3.535 | 0.593 | 1.6112 / 24.0 | asphere |
| 10 | -0.78 | 0.51 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.30751 | -1.0014E-03 | 4.1447E-02 | -1.3627E-01 | -1.6963E-01 | 1.3831E+00 | -2.3696E+00 | 1.2103E+00 |
| 4 | -0.82747 | 6.0922E-03 | 1.9652E-01 | -3.2552E+00 | 1.7963E+01 | -4.8798E+01 | 6.5069E+01 | -3.4413E+01 |
| 5 | -0.016824 | 1.8296E-02 | 6.6535E-02 | -1.3207E+00 | 9.5068E+00 | -3.3256E+01 | 5.7424E+01 | -3.875E+01 |
| 6 | -70.384 | 7.5911E-02 | 4.667E-01 | -2.9461E+00 | 4.4903E-01 | 3.4056E+01 | -9.266E+01 | 7.3346E+01 |
| 7 | -11.416 | -1.3078E+00 | -4.4991E+01 | 1.6637E+03 | -2.9956E+04 | 2.9324E+05 | -1.4833E+06 | 3.0207E+06 |
| 8 | 1.9567 | 3.6756E+00 | -1.3521E+02 | 4.7624E+03 | -9.4572E+04 | 1.0461E+06 | -5.9625E+06 | 1.3534E+07 |
| 9 | -100 | -3.4264E-01 | -5.1362E+00 | 5.4073E+01 | -2.8842E+02 | 8.9236E+02 | -1.4346E+03 | 9.1668E+02 |
| 10 | -0.71146 | -4.7921E-01 | -1.5559E+00 | 2.1561E+01 | -1.2944E+02 | 3.8732E+02 | -5.8604E+02 | 3.4941E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.0225 | printed | Table 11 and 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.694, 1.636). The printed focal lengths of the single
  elements do not fit these: over all embodiments they give 1.6809 for 1.694, 1.6112 for 1.636.
  Glass of 1.694 / 53.2 has this index near 0.94 um. The lens is written with these calculated
  indices; with them the printed focal length and image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.

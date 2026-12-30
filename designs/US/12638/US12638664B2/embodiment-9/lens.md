# Microscope built into a smartphone, 2x, embodiment 9

- lens: US12638664B2/embodiment-9
- source: US12638664B2
- example: Ninth embodiment, Tables 9A and 9B, in text.md
- type: microscope system
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -2.46
- numerical_aperture: 0.054
- wavelength_um: 0.5876
- reading: AI

## Description

A complete small microscope for a smartphone, for Revolteq Technologies Private Limited, from the
patent "Inbuilt microscopy with light guiding elements for smartphone and other devices". The
specimen lies just outside the cover plate. A first group of plastic lenses in front of the stop and
the lenses of a phone camera behind it make a picture on the sensor, 2 times as large by the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.0415 from surface 1.
- Stop: surface 13.
- Aperture: numerical aperture 0.054.
- Half field: 16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.075 | 1.52 / 64.2 | cover plate |
| 2 | infinity | 0.25 | air |  |
| 3 | -0.37453 | 0.138 | 1.54 / 55.9 | first lens of the microscope part, asphere |
| 4 | -0.80645 | 0.111 | air | asphere |
| 5 | -25 | 0.138 | 1.54 / 55.9 | asphere |
| 6 | -1.5649 | 0.225 | air | asphere |
| 7 | 1.1521 | 0.335 | 1.54 / 55.9 | asphere |
| 8 | 3.3557 | 0.227 | air | asphere |
| 9 | -0.67114 | 0.108 | 1.63 / 23.4 | asphere |
| 10 | -1.8416 | 0.058 | air | asphere |
| 11 | -12.5 | 0.161 | 1.54 / 55.9 | asphere |
| 12 | -0.59524 | 0.024 | air | asphere |
| 13 | infinity | 0.241 | air | aperture stop |
| 14 | 2.079 | 0.403 | 1.54 / 55.9 | asphere |
| 15 | -30.488 | 0.419 | air | asphere |
| 16 | -3.6765 | 0.3 | 1.63 / 23.4 | asphere |
| 17 | -22.321 | 0.383 | air | asphere |
| 18 | -1.5625 | 0.583 | 1.53 / 55.8 | asphere |
| 19 | -1.3106 | 0.05 | air | asphere |
| 20 | 1.4577 | 0.373 | 1.53 / 55.8 | asphere |
| 21 | 0.96154 | 0.239 | air | asphere |
| 22 | 0.95238 | 0.46 | 1.53 / 55.8 | asphere |
| 23 | 1.1779 | 1 | air | asphere |
| 24 | infinity | 0.21 | 1.52 / 64.2 | filter plate |
| 25 | infinity | 0.528 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.76 | 1.92E+00 | -4.78E+00 | 8.64E+00 | -5.63E+00 | -3.37E+00 | 3.69E+00 | 0 |
| 4 | -20 | 2.78E+00 | -6.49E+00 | 5.8E+00 | -1.92E+00 | 0 | 0 | 0 |
| 5 | -1 | -1.88E+00 | 7.26E+00 | -9.36E+00 | 3.99E+00 | 7.82E-01 | 0 | 0 |
| 6 | -1.99 | 1.07E-01 | 1.69E+00 | 2.18E+00 | -1.97E-01 | -6.97E+00 | 0 | 0 |
| 7 | 3.1 | 1.67E+00 | -5.58E+00 | 2E+01 | -3.12E+01 | 0 | 0 | 0 |
| 8 | -1 | 1.55E+00 | -2.85E+00 | 5.13E+01 | -2.4E+02 | 1.62E+01 | 5.9E+03 | -2.41E+04 |
| 9 | -4.45 | 1.27E-01 | -1.91E+01 | 9.15E+01 | -3.51E+02 | 0 | 0 | 0 |
| 10 | -20 | 2.29E+00 | -2.33E+01 | 1.2E+02 | -1.77E+02 | 0 | 0 | 0 |
| 11 | -1 | 6.28E-01 | -1.27E+01 | 9.43E+01 | -5.25E+02 | 0 | 0 | 0 |
| 12 | 0.034 | -1.61E-01 | -2.37E+00 | 1.85E+01 | 2.63E+02 | -2.61E+01 | 0 | 0 |
| 14 | -2.35 | -1.86E-02 | -8.14E-02 | -7.46E-02 | -1.1E-01 | -6.27E-02 | -1.1E-01 | -2.51E-01 |
| 15 | 1 | -1.25E-01 | -1.54E-01 | -2.52E-02 | -1.49E-02 | -2.54E-01 | -3.42E-01 | 1.58E+00 |
| 16 | 0.479 | -9.81E-02 | -1.11E-01 | -3.56E-02 | 2.38E-02 | 2.22E-01 | 2.09E-01 | -1.67E-01 |
| 17 | 1 | 3.93E-02 | -4.43E-02 | 1.25E-03 | 1.61E-02 | 6.4E-03 | 2.99E-02 | -1.46E-02 |
| 18 | -9.88 | -9.92E-02 | 1.62E-01 | -8.81E-02 | 2.3E-02 | -1.84E-02 | 6.52E-03 | 3.43E-03 |
| 19 | -1.09 | -3.86E-02 | 3.29E-02 | -2.99E-03 | 1.07E-02 | -9.28E-04 | -7.82E-04 | 0 |
| 20 | -7.55 | -3.67E-02 | 1.1E-02 | -2.38E-03 | 2.84E-04 | 1.02E-05 | -5.54E-06 | 0 |
| 21 | -5.54 | -2.63E-02 | 3.8E-03 | -8.51E-04 | 6.95E-05 | 3.6E-07 | -1.55E-07 | 0 |
| 22 | -4.1 | -1.58E-02 | -7.24E-04 | 4.03E-05 | 3.68E-06 | 1.29E-06 | 0 | 0 |
| 23 | -4.1 | -2.1E-02 | -1.57E-04 | 4.25E-05 | 8.96E-06 | 2.59E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0945 | mm | 0.0162 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.0945, calculated 1.1100: the indices are printed with two
  decimals only.
- The column "Radius of curvature" of this table holds the curvature, 1 / radius, in 1/mm. The radii
  here are calculated from it. With the numbers taken as radii the light does not get through the
  lens; as curvatures they give the printed focal length.
- The numerical aperture 0.054 is the one at the image: with it the printed Airy radius of 6.786 µm
  follows (0.61 × wavelength / NA).
- The patent gives a magnification of 2×. The table gives -2.46, so the printed one is not used as
  an expected value.
- With the printed image distance of 0.528 the image is out of focus on the axis: paraxial rays meet
  0.654 behind the last surface. The best focus at the printed aperture is 0.681 behind it, with a
  path difference of 0.03 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

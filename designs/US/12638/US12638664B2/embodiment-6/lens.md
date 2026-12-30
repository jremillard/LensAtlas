# Microscope built into a smartphone, 3x, embodiment 6

- lens: US12638664B2/embodiment-6
- source: US12638664B2
- example: Sixth embodiment, Tables 6A and 6B, in text.md
- type: microscope system
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -3.74
- numerical_aperture: 0.059
- wavelength_um: 0.5876
- reading: AI

## Description

A complete small microscope for a smartphone, for Revolteq Technologies Private Limited, from the
patent "Inbuilt microscopy with light guiding elements for smartphone and other devices". The
specimen lies just outside the cover plate. A first group of plastic lenses in front of the stop and
the lenses of a phone camera behind it make a picture on the sensor, 3 times as large by the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.183 from surface 1.
- Stop: surface 13.
- Aperture: numerical aperture 0.059.
- Half field: 13 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.075 | 1.517 / 64.2 | cover plate |
| 2 | infinity | 0.125 | air |  |
| 3 | -0.37037 | 0.211 | 1.54 / 56.1 | first lens of the microscope part, asphere |
| 4 | -0.41667 | 0.013 | air | asphere |
| 5 | 0.36101 | 0.124 | 1.64 / 23.3 | asphere |
| 6 | 0.22727 | 0.0635 | air | asphere |
| 7 | 0.4878 | 0.145 | 1.54 / 56.1 | asphere |
| 8 | 1.9802 | 0.102 | air | asphere |
| 9 | -0.68027 | 0.0575 | 1.64 / 23.3 | asphere |
| 10 | -1.9194 | 0.0193 | air | asphere |
| 11 | -41.494 | 0.161 | 1.54 / 56.1 | asphere |
| 12 | -0.42194 | 0.123 | air | asphere |
| 13 | infinity | 0.5 | air | aperture stop |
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
| 25 | infinity | 0.497 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -5.52 | 5E+00 | -2.43E+01 | 9.01E+01 | -1.76E+02 | 5.51E+01 | 4.63E+02 | -6.25E+02 |
| 4 | -14.1 | 9.36E+00 | -4.48E+01 | 5.94E+01 | 1.15E+02 | -4.32E+02 | 4.28E+02 | -1.24E+02 |
| 5 | -3.74 | 9.57E+00 | -1.04E+02 | 2.28E+02 | -6.22E+02 | 1.2E+04 | -5.08E+04 | 5.87E+04 |
| 6 | -6.57 | 2.06E+01 | -3.09E+02 | 2.83E+02 | 1.72E+04 | 6.57E+04 | -2.35E+06 | 1.06E+07 |
| 7 | -29.4 | 2.32E+01 | -4.2E+02 | 4.84E+03 | -3.94E+04 | 1.98E+05 | 6.08E+05 | -1.16E+07 |
| 8 | 12.8 | 4.76E+00 | 7.04E+00 | -9.63E+02 | 2.74E+04 | -2.1E+05 | 6.26E+05 | -1.71E+07 |
| 9 | -1.95 | -9.18E-01 | -1.04E+01 | -9.83E+02 | 2.97E+04 | -3.41E+05 | -1.18E+06 | 1.88E+07 |
| 10 | 0 | 1.12E+00 | 1.82E+01 | -3.64E+02 | 9.62E+03 | 1.35E+05 | -4.8E+06 | 1.98E+07 |
| 11 | 0 | 3.39E-01 | 4.16E+01 | -3.51E+02 | 1.27E+04 | -1.89E+04 | 1.74E+05 | -9.54E+06 |
| 12 | -0.337 | -3.93E-01 | -9.26E+00 | 3.53E+02 | -5.95E+03 | 1.18E+05 | -4.45E+05 | 7.08E+06 |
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
| f | focal length |  | 0.9843 | mm | 0.0113 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 0.9843, calculated 0.9951: the indices are printed with two
  decimals only.
- The column "Radius of curvature" of this table holds the curvature, 1 / radius, in 1/mm. The radii
  here are calculated from it. With the numbers taken as radii the light does not get through the
  lens; as curvatures they give the printed focal length.
- The numerical aperture 0.059 is the one at the image: with it the printed Airy radius of 6.28 µm
  follows (0.61 × wavelength / NA).
- The patent gives a magnification of 3×. The table gives -3.74, so the printed one is not used as
  an expected value.
- With the printed image distance of 0.497 the image is out of focus on the axis: paraxial rays meet
  0.647 behind the last surface. The best focus at the printed aperture is 0.755 behind it, with a
  path difference of 0.02 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

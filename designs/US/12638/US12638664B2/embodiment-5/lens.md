# Microscope built into a smartphone, 2x, embodiment 5

- lens: US12638664B2/embodiment-5
- source: US12638664B2
- example: Fifth embodiment, Tables 5A and 5B, in text.md
- type: microscope system
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -2.0
- numerical_aperture: 0.05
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

- Object at a distance of 0.249 from surface 1.
- Stop: surface 13.
- Aperture: numerical aperture 0.05.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.105 | 1.52 / 64.2 | cover plate |
| 2 | infinity | 0.501 | air |  |
| 3 | -0.58824 | 0.23 | 1.53 / 55.8 | first lens of the microscope part, asphere |
| 4 | -0.47393 | 0.12 | air | asphere |
| 5 | -0.48077 | 0.187 | 1.53 / 55.8 | asphere |
| 6 | -0.72993 | 0.025 | air | asphere |
| 7 | 0.65359 | 0.292 | 1.53 / 55.8 | asphere |
| 8 | 0.78125 | 0.192 | air | asphere |
| 9 | 11.148 | 0.15 | 1.63 / 23.4 | asphere |
| 10 | 1.8349 | 0.21 | air | asphere |
| 11 | 15.244 | 0.202 | 1.54 / 55.9 | asphere |
| 12 | -1.0384 | 0.032 | air | asphere |
| 13 | infinity | 0.186 | air | aperture stop |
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
| 3 | -4.1 | 1.68E-01 | 5.01E-03 | -5.44E-03 | -4.59E-03 | -5.31E-04 | 0 | 0 |
| 4 | -4.1 | 1.26E-01 | 2.32E-02 | -5.16E-03 | -1.88E-03 | -2.64E-03 | 0 | 0 |
| 5 | -5.54 | 2.11E-01 | -1.21E-01 | 1.09E-01 | -3.56E-02 | -7.38E-04 | 1.27E-03 | 0 |
| 6 | -7.55 | 2.94E-01 | -3.52E-01 | 3.04E-01 | -1.46E-01 | -2.09E-02 | 4.53E-02 | 0 |
| 7 | -1.09 | 3.09E-01 | -1.05E+00 | 3.82E-01 | -5.46E+00 | 1.9E+00 | 6.41E+00 | 0 |
| 8 | -9.88 | 7.94E-01 | -5.19E+00 | 1.13E+01 | -1.18E+01 | 3.77E+01 | -5.34E+01 | -1.12E+02 |
| 9 | 1 | -3.14E-01 | 1.42E+00 | -1.61E-01 | -8.23E+00 | -1.31E+01 | -2.45E+02 | 4.79E+02 |
| 10 | 0.479 | 7.85E-01 | 3.55E+00 | 4.56E+00 | -1.22E+01 | -4.54E+02 | -1.72E+03 | 5.46E+03 |
| 11 | 1 | 9.98E-01 | 4.93E+00 | 3.22E+00 | 7.63E+00 | 5.2E+02 | 2.8E+03 | -5.18E+04 |
| 12 | -2.35 | 1.49E-01 | 2.61E+00 | 9.55E+00 | 5.65E+01 | 1.28E+02 | 9.01E+02 | 8.23E+03 |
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
| f | focal length |  | 1.4298 | mm | 0.0057 | printed | text |
| magnification | lateral magnification |  | -2 |  | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `magnification` is printed as a round number, 2×, calculated -2.020.
- The column "Radius of curvature" of this table holds the curvature, 1 / radius, in 1/mm. The radii
  here are calculated from it. With the numbers taken as radii the light does not get through the
  lens; as curvatures they give the printed focal length.
- The numerical aperture 0.050 is the one at the image: with it the printed Airy radius of 7.142 µm
  follows (0.61 × wavelength / NA).
- With the printed image distance of 0.497 the image is out of focus on the axis: paraxial rays meet
  0.530 behind the last surface. The best focus at the printed aperture is 0.528 behind it, with a
  path difference of 0.00 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

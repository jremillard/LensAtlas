# Microscope built into a smartphone, 1x, embodiment 8

- lens: US12265209B2/embodiment-8
- source: US12265209B2
- example: Eighth embodiment, Tables 8A and 8B, in text.md
- type: microscope system
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -2.07
- numerical_aperture: 0.068
- wavelength_um: 0.5876
- reading: AI

## Description

A complete small microscope for a smartphone, for Scopgenx Private Limited, from the patent
"Smartphone and/or other devices with high resolution microscopic features". The specimen lies just
outside the cover plate. A first group of plastic lenses in front of the stop and the lenses of a
phone camera behind it make a picture on the sensor, 1 times as large by the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.225 from surface 1.
- Stop: surface 15.
- Aperture: numerical aperture 0.068.
- Half field: 18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | 1.52 / 64.2 | cover plate |
| 2 | infinity | 0.25 | air |  |
| 3 | -0.97087 | 0.615 | 1.54 / 55.9 | first lens of the microscope part, asphere |
| 4 | -1.1468 | 0.036 | air | asphere |
| 5 | 0.57471 | 0.15 | 1.64 / 23.3 | asphere |
| 6 | 0.40984 | 0.174 | air | asphere |
| 7 | 1.2469 | 0.18 | 1.54 / 55.9 | asphere |
| 8 | 102.67 | 0.093 | air | asphere |
| 9 | -2.4752 | 0.137 | 1.54 / 55.9 | asphere |
| 10 | -3.9526 | 0.19 | air | asphere |
| 11 | -0.84034 | 0.12 | 1.64 / 23.3 | asphere |
| 12 | -1.5221 | 0.018 | air | asphere |
| 13 | -23.866 | 0.262 | 1.54 / 55.9 | asphere |
| 14 | -0.84746 | 0.225 | air | asphere |
| 15 | infinity | 0.166 | air | aperture stop |
| 16 | 2.1186 | 0.706 | 1.53 / 56.2 | asphere |
| 17 | -8.4034 | 0.045 | air | asphere |
| 18 | 2.3256 | 0.28 | 1.64 / 23.9 | asphere |
| 19 | 1.2706 | 0.304 | air | asphere |
| 20 | 11.494 | 0.488 | 1.53 / 56.2 | asphere |
| 21 | -14.771 | 0.04 | air | asphere |
| 22 | 7.1429 | 0.3 | 1.53 / 56.2 | asphere |
| 23 | 279.33 | 0.479 | air | asphere |
| 24 | -1.7241 | 0.308 | 1.64 / 23.9 | asphere |
| 25 | -2.451 | 0.025 | air | asphere |
| 26 | 3.2787 | 0.603 | 1.53 / 56.2 | asphere |
| 27 | -2.2779 | 0.106 | air | asphere |
| 28 | -2.7701 | 0.5 | 1.53 / 56.2 | asphere |
| 29 | 1.938 | 0.2 | air | asphere |
| 30 | infinity | 0.3 | 1.52 / 64.2 | filter plate |
| 31 | infinity | 0.517 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -9.11 | 4.15E-01 | -6.53E-01 | 1.06E+00 | -1.15E+00 | 7.89E-01 | -3E-01 | 4.7E-02 |
| 4 | -31.6 | 1.03E+00 | -2.24E+00 | 5.36E+00 | -1.08E+01 | 1.21E+01 | -6.73E+00 | 1.47E+00 |
| 5 | -0.817 | -1.08E+00 | 1.21E+00 | -2.26E+00 | -4.32E+00 | 6.56E+00 | 2.08E+01 | -2.68E+01 |
| 6 | -3.79 | 3.97E-01 | 4.54E-01 | -1.55E+01 | 2.7E+01 | 2.18E+01 | -3.95E+01 | -1.31E+01 |
| 7 | 1.64 | 3.52E-01 | 5.65E-01 | -3.49E+00 | -1.87E+01 | 7.33E+00 | 5.4E+01 | 0 |
| 8 | -40 | 7.77E-01 | 1.79E-01 | -8.55E-01 | 1.87E+01 | 1.67E+01 | -7.5E+02 | 1.59E+03 |
| 9 | 0 | 6.28E-01 | 3.47E-01 | 3.39E+00 | -7.31E-01 | 5.34E-07 | 0 | 0 |
| 10 | 0 | 5.64E-01 | 1.37E+00 | -7.81E+00 | 2.17E+01 | 8.19E-08 | 0 | 0 |
| 11 | -5.06 | -2.03E-02 | -1.35E+00 | -1.21E+01 | 1.17E+02 | -3.14E+02 | 1.99E+02 | 0 |
| 12 | -20.8 | 5.7E-01 | -4.05E+00 | 4.61E+00 | 6.25E+01 | -9.19E+01 | -1.24E+02 | 0 |
| 13 | 5 | 3.64E-01 | -4.04E+00 | 1.39E+01 | 5.71E+00 | -8.78E+01 | 2.99E+02 | 0 |
| 14 | 0.187 | 4.95E-03 | -9.07E-01 | 6.41E+00 | 1.75E+00 | -2.04E+02 | 6.35E+02 | 0 |
| 16 | -0.261 | 3.25E-03 | -5.11E-04 | -3.4E-03 | -1.19E-03 | 2.92E-03 | -1.26E-03 | 0 |
| 17 | 0 | 4.13E-02 | -1.58E-02 | -3.81E-03 | 4.4E-03 | 7.49E-04 | -1.3E-03 | 0 |
| 18 | -13.4 | -9.52E-03 | -1.84E-02 | 2.12E-02 | -2.9E-03 | -3.17E-03 | 4.17E-04 | 5.04E-07 |
| 19 | -3.68 | 8.58E-04 | 1.71E-03 | 2.51E-02 | -2.48E-02 | 8.75E-03 | 3.16E-04 | -5.85E-08 |
| 20 | 41.8 | 6.04E-02 | -2.28E-02 | 2.34E-02 | -3.67E-02 | 2.8E-02 | -1.07E-02 | -8.1E-06 |
| 21 | 0 | -1.03E-02 | -1.35E-02 | 1.73E-02 | -8.88E-03 | -7.4E-03 | -8.86E-12 | 6.14E-13 |
| 22 | 0 | -9.73E-02 | -2.89E-02 | 3.96E-03 | 3.91E-02 | -1.46E-02 | 1.59E-11 | 9.79E-13 |
| 23 | 0 | -4.14E-02 | -4.82E-02 | -3.18E-03 | 4.3E-02 | -1.93E-02 | 5.57E-03 | 2.18E-06 |
| 24 | 0.724 | 2.25E-01 | -1.63E-01 | 8.52E-02 | -1.88E-02 | -3.12E-03 | 2.39E-03 | 0 |
| 25 | -1.8 | -1.13E-02 | 1.41E-02 | -7.16E-03 | -2.79E-04 | 4.71E-04 | 0 | 0 |
| 26 | -13.2 | -9.8E-02 | 2.57E-02 | -1.85E-02 | 1.27E-03 | 8.92E-04 | 0 | 0 |
| 27 | -25.8 | 5.3E-02 | -4.13E-02 | 3.9E-03 | 1.42E-03 | -2.73E-04 | 0 | 0 |
| 28 | -3.71 | -2.62E-03 | 1.49E-03 | 1.23E-04 | 3.75E-05 | -2.63E-06 | -1.78E-06 | 1.88E-07 |
| 29 | -18.2 | -3.21E-02 | 5.14E-03 | -7.9E-04 | -1.13E-05 | 4.63E-06 | 6.44E-07 | -4.67E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0786 | mm | 0.0242 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.0786, calculated 1.1016: the indices are printed with two
  decimals only.
- The column "Radius of curvature" of this table holds the curvature, 1 / radius, in 1/mm. The radii
  here are calculated from it. With the numbers taken as radii the light does not get through the
  lens; as curvatures they give the printed focal length.
- The numerical aperture 0.068 is the one at the image: with it the printed Airy radius of 5.378 µm
  follows (0.61 × wavelength / NA).
- The patent gives a magnification of 1×. The table gives -2.07, so the printed one is not used as
  an expected value.
- With the printed image distance of 0.517 the image is out of focus on the axis: paraxial rays meet
  0.633 behind the last surface. The best focus at the printed aperture is 0.694 behind it, with a
  path difference of 0.02 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

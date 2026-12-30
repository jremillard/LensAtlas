# Microscope built into a smartphone, 2x, embodiment 5

- lens: US12265209B2/embodiment-5
- source: US12265209B2
- example: Fifth embodiment, Tables 5A and 5B, in text.md
- type: microscope system
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -2.28
- numerical_aperture: 0.041
- wavelength_um: 0.5876
- reading: AI

## Description

A complete small microscope for a smartphone, for Scopgenx Private Limited, from the patent
"Smartphone and/or other devices with high resolution microscopic features". The specimen lies just
outside the cover plate. A first group of plastic lenses in front of the stop and the lenses of a
phone camera behind it make a picture on the sensor, 2 times as large by the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.249 from surface 1.
- Stop: surface 13.
- Aperture: numerical aperture 0.041.
- Half field: 20 degrees.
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
| 12 | -1.0384 | 0.0315 | air | asphere |
| 13 | infinity | 0.2 | air | aperture stop |
| 14 | 1.6863 | 0.403 | 1.54 / 56.1 | asphere |
| 15 | 165.84 | 0.077 | air | asphere |
| 16 | 7.6923 | 0.23 | 1.64 / 23.3 | asphere |
| 17 | 2.7174 | 0.409 | air | asphere |
| 18 | -7.9365 | 0.58 | 1.54 / 56.1 | asphere |
| 19 | -1.9531 | 0.254 | air | asphere |
| 20 | -0.90909 | 0.494 | 1.64 / 23.3 | asphere |
| 21 | -1.443 | 0.052 | air | asphere |
| 22 | 1.6667 | 0.842 | 1.54 / 56.1 | asphere |
| 23 | 1.4793 | 0.5 | air | asphere |
| 24 | infinity | 0.3 | 1.517 / 64.2 | filter plate |
| 25 | infinity | 1.05 | air |  |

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
| 14 | -0.337 | 6.14E-03 | 9.04E-03 | -2.16E-02 | 2.27E-02 | -2.81E-02 | 6.64E-03 | -6.6E-03 |
| 15 | 0 | -5.3E-03 | -4.06E-02 | 2.14E-02 | -4.85E-02 | 4.5E-03 | -2.59E-03 | 8.88E-03 |
| 16 | 0 | -1.74E-02 | -1.77E-02 | 2.22E-02 | -3.67E-02 | -3.22E-02 | 7.15E-02 | -1.85E-02 |
| 17 | -1.95 | 1.43E-02 | 1.01E-02 | 6E-02 | -1.13E-01 | 8.13E-02 | 1.76E-02 | -1.75E-02 |
| 18 | 12.8 | -7.43E-02 | -6.88E-03 | 5.88E-02 | -1.05E-01 | 5.02E-02 | -9.33E-03 | 1.59E-02 |
| 19 | -29.4 | -3.63E-01 | 4.11E-01 | -2.96E-01 | 1.5E-01 | -4.73E-02 | -9.06E-03 | 1.08E-02 |
| 20 | -6.57 | -3.22E-01 | 3.02E-01 | -1.73E-02 | -6.57E-02 | -1.57E-02 | 3.5E-02 | -9.88E-03 |
| 21 | -3.74 | -1.5E-01 | 1.02E-01 | -1.39E-02 | 2.37E-03 | -2.86E-03 | 7.57E-04 | -5.47E-05 |
| 22 | -14.1 | -1.46E-01 | 4.38E-02 | -3.63E-03 | -4.38E-04 | 1.03E-04 | -6.37E-06 | 1.16E-07 |
| 23 | -5.52 | -7.82E-02 | 2.38E-02 | -5.5E-03 | 6.72E-04 | -1.31E-05 | -6.9E-06 | 5.82E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2985 | mm | 0.0052 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Sign corrected: K of surface 12 (2.35 printed, -2.35 taken). The same lens surfaces stand, some of
  them scaled or turned round, in other embodiments of this patent and of US12638664B2 with the
  other sign, and with it the light on the axis comes together.
- The column "Radius of curvature" of this table holds the curvature, 1 / radius, in 1/mm. The radii
  here are calculated from it. With the numbers taken as radii the light does not get through the
  lens; as curvatures they give the printed focal length.
- The numerical aperture 0.041 is the one at the image: with it the printed Airy radius of 8.818 µm
  follows (0.61 × wavelength / NA).
- The patent gives a magnification of 2×. The table gives -2.28, so the printed one is not used as
  an expected value.
- With the printed image distance of 1.05 the image is out of focus on the axis: paraxial rays meet
  1.048 behind the last surface. The best focus at the printed aperture is 1.058 behind it, with a
  path difference of 0.00 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

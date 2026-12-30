# Microscope built into a smartphone, 1x, embodiment 11

- lens: US12265209B2/embodiment-11
- source: US12265209B2
- example: Eleventh embodiment, Tables 11A and 11B, in text.md
- type: microscope system
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.68
- numerical_aperture: 0.072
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

- Object at a distance of 0.224 from surface 1.
- Stop: surface 17.
- Aperture: numerical aperture 0.072.
- Half field: 38.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.105 | 1.52 / 64.2 | cover plate |
| 2 | infinity | 0.15 | air |  |
| 3 | -3.0211 | 0.19 | 1.51 / 56.5 | first lens of the microscope part, asphere |
| 4 | 2.3585 | 0.525 | air | asphere |
| 5 | -1.6502 | 0.249 | 1.54 / 56 | asphere |
| 6 | -0.78125 | 0.02 | air | asphere |
| 7 | 0.92593 | 0.185 | 1.61 / 26.9 | asphere |
| 8 | 0.60976 | 0.202 | air | asphere |
| 9 | 2.4752 | 0.303 | 1.54 / 56 | asphere |
| 10 | -8.0645 | 0.119 | air | asphere |
| 11 | -4.2918 | 0.116 | 1.67 / 19.5 | asphere |
| 12 | -9.3458 | 0.233 | air | asphere |
| 13 | -1.0977 | 0.115 | 1.61 / 26.9 | asphere |
| 14 | -1.9194 | 0.02 | air | asphere |
| 15 | -44.444 | 0.392 | 1.54 / 56 | asphere |
| 16 | -1.1521 | 0.224 | air | asphere |
| 17 | infinity | 0.5 | air | aperture stop |
| 18 | 1.6892 | 0.523 | 1.54 / 55.9 | asphere |
| 19 | 47.847 | 0.036 | air | asphere |
| 20 | 3.0395 | 0.24 | 1.64 / 23.3 | asphere |
| 21 | 1.6863 | 0.38 | air | asphere |
| 22 | 7.9365 | 0.274 | 1.54 / 55.9 | asphere |
| 23 | 4.9505 | 0.186 | air | asphere |
| 24 | -205.34 | 0.36 | 1.54 / 55.9 | asphere |
| 25 | -2.4938 | 0.347 | air | asphere |
| 26 | -0.81967 | 0.3 | 1.64 / 23.3 | asphere |
| 27 | -1.1494 | 0.072 | air | asphere |
| 28 | 2.2936 | 1.23 | 1.54 / 55.9 | asphere |
| 29 | 1.9455 | 0.5 | air | asphere |
| 30 | infinity | 0.3 | 1.52 / 64.2 | filter plate |
| 31 | infinity | 0.449 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.204 | 5.3E-01 | -3.19E-01 | -9.68E-02 | 2.3E-01 | -1.19E-01 | 2.64E-02 | -2.19E-03 |
| 4 | -12.5 | 6.03E-01 | -2.3E-01 | -5.58E-01 | 6.37E-01 | -2.86E-01 | 6.1E-02 | -5.07E-03 |
| 5 | -6.66 | -2.21E-01 | 1.27E+00 | -2.13E+00 | 2.03E+00 | -1.13E+00 | 3.37E-01 | -4.18E-02 |
| 6 | -7.07 | -2.04E-01 | 1.11E+00 | -1.8E+00 | 1.67E+00 | -7.59E-01 | 1.27E-01 | 9E-04 |
| 7 | -0.826 | -3.68E-01 | 1.96E+00 | -6.79E+00 | 1.2E+01 | -1.23E+01 | 6.67E+00 | -1.43E+00 |
| 8 | -5.26 | 1.68E-01 | 1.02E+00 | -3.52E+00 | -2.01E+00 | 1.52E+01 | -1.7E+01 | 6.04E+00 |
| 9 | -0.883 | 4.15E-01 | -1.15E+00 | 6.46E+00 | -2.22E+01 | 3.09E+01 | -1.49E+01 | 0 |
| 10 | -34.3 | 4.64E-01 | -1.67E+00 | 8.39E+00 | -2.67E+01 | 3.82E+01 | -1.98E+01 | 0 |
| 11 | -67.4 | 2.72E-01 | -9.05E-01 | 8E+00 | -2.92E+01 | 4.78E+01 | -3.23E+01 | 0 |
| 12 | -99 | 3.45E-01 | -6.47E-01 | 9.97E+00 | -3.92E+01 | 7.88E+01 | -6.37E+01 | 0 |
| 13 | -5.82 | 1.5E-01 | -1.11E+00 | 4.32E+00 | -1.28E+01 | 2.31E+01 | -1.66E+01 | 0 |
| 14 | -5.91 | 8.03E-01 | -3.81E+00 | 1.19E+01 | -2.61E+01 | 3.27E+01 | -1.99E+01 | 0 |
| 15 | 58.2 | 3.4E-01 | -2.11E+00 | 7.57E+00 | -1.45E+01 | 1.48E+01 | -5.86E+00 | 0 |
| 16 | -0.305 | -4.83E-03 | -2.03E-01 | 1.24E+00 | -3.13E+00 | 4.64E+00 | -1.81E+00 | 0 |
| 18 | 0.187 | -6.19E-04 | 2.84E-02 | -5.01E-02 | -3.41E-03 | 9.96E-02 | -7.75E-02 | 0 |
| 19 | 5 | -4.55E-02 | 1.26E-01 | -1.08E-01 | -1.12E-02 | 4.29E-02 | -3.65E-02 | 0 |
| 20 | -20.8 | -7.12E-02 | 1.27E-01 | -3.61E-02 | -1.22E-01 | 4.49E-02 | 1.52E-02 | 0 |
| 21 | -5.06 | 2.54E-03 | 4.21E-02 | 9.49E-02 | -2.29E-01 | 1.53E-01 | -2.43E-02 | 0 |
| 22 | 0 | -7.05E-02 | -4.28E-02 | 6.1E-02 | -4.24E-02 | -4E-11 | 0 | 0 |
| 23 | 0 | -7.85E-02 | -1.09E-02 | -2.65E-02 | 1.43E-03 | -2.61E-10 | 0 | 0 |
| 24 | -40 | -9.72E-02 | -5.61E-03 | 6.68E-03 | -3.66E-02 | -8.14E-03 | 9.16E-02 | -4.85E-02 |
| 25 | 1.64 | -4.4E-02 | -1.77E-02 | 2.72E-02 | 3.65E-02 | -3.58E-03 | -6.59E-03 | 0 |
| 26 | -3.79 | -4.96E-02 | -1.42E-02 | 1.21E-01 | -5.28E-02 | -1.06E-02 | 4.82E-03 | 4.01E-04 |
| 27 | -0.817 | 1.35E-01 | -3.79E-02 | 1.77E-02 | 8.43E-03 | -3.2E-03 | -2.54E-03 | 8.16E-04 |
| 28 | -31.6 | -1.28E-01 | 7.01E-02 | -4.19E-02 | 2.1E-02 | -5.9E-03 | 8.22E-04 | -4.49E-05 |
| 29 | -9.11 | -5.19E-02 | 2.04E-02 | -8.27E-03 | 2.25E-03 | -3.85E-04 | 3.66E-05 | -1.43E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3481 | mm | 0.024 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.3481, calculated 1.3710: the indices are printed with two
  decimals only.
- Signs corrected: A8 of surface 5 (2.13 printed, -2.13 taken), A6 of surface 9 (1.15 printed, -1.15
  taken), A6 of surface 10 (1.67 printed, -1.67 taken), A6 of surface 13 (1.11 printed, -1.11
  taken), A6 of surface 14 (3.81 printed, -3.81 taken), A6 of surface 15 (2.11 printed, -2.11
  taken), K of surface 20 (20.8 printed, -20.8 taken). The same lens surfaces stand, some of them
  scaled or turned round, in other embodiments of this patent and of US12638664B2 with the other
  sign, and with it the light on the axis comes together.
- The column "Radius of curvature" of this table holds the curvature, 1 / radius, in 1/mm. The radii
  here are calculated from it. With the numbers taken as radii the light does not get through the
  lens; as curvatures they give the printed focal length.
- The numerical aperture 0.072 is the one at the image: with it the printed Airy radius of 5.063 µm
  follows (0.61 × wavelength / NA).
- The patent gives a magnification of 1×. The table gives -1.68, so the printed one is not used as
  an expected value.
- With the printed image distance of 0.449 the image is out of focus on the axis: paraxial rays meet
  0.514 behind the last surface. The best focus at the printed aperture is 0.579 behind it, with a
  path difference of 0.04 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Microscope built into a smartphone, 1x, embodiment 9

- lens: US12265209B2/embodiment-9
- source: US12265209B2
- example: Ninth embodiment, Tables 9A and 9B, in text.md
- type: microscope system
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -2.06
- numerical_aperture: 0.0598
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
- Aperture: numerical aperture 0.0598.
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
| 18 | 2.3041 | 0.783 | 1.54 / 56 | asphere |
| 19 | 89.286 | 0.04 | air | asphere |
| 20 | 3.8462 | 0.23 | 1.61 / 26.9 | asphere |
| 21 | 2.193 | 0.466 | air | asphere |
| 22 | 18.727 | 0.231 | 1.67 / 19.5 | asphere |
| 23 | 8.547 | 0.238 | air | asphere |
| 24 | 16.103 | 0.606 | 1.54 / 56 | asphere |
| 25 | -4.9505 | 0.404 | air | asphere |
| 26 | -1.2165 | 0.37 | 1.61 / 26.9 | asphere |
| 27 | -1.845 | 0.04 | air | asphere |
| 28 | 1.5625 | 0.498 | 1.54 / 56 | asphere |
| 29 | 3.3003 | 1.05 | air | asphere |
| 30 | -4.717 | 0.38 | 1.51 / 56.5 | asphere |
| 31 | 6.0606 | 0.3 | air | asphere |
| 32 | infinity | 0.21 | 1.52 / 64.2 | filter plate |
| 33 | infinity | 0.294 | air |  |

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
| 18 | -0.305 | 6.03E-04 | 6.34E-03 | -9.72E-03 | 6.11E-03 | -2.27E-03 | 2.21E-04 | 0 |
| 19 | 58.2 | -4.25E-02 | 6.59E-02 | -5.91E-02 | 2.83E-02 | -7.22E-03 | 7.16E-04 | 0 |
| 20 | -5.91 | -1E-01 | 1.19E-01 | -9.27E-02 | 5.1E-02 | -1.6E-02 | 2.43E-03 | 0 |
| 21 | -5.82 | -1.87E-02 | 3.48E-02 | -3.37E-02 | 2.51E-02 | -1.13E-02 | 2.02E-03 | 0 |
| 22 | -99 | -4.32E-02 | 2.02E-02 | -7.79E-02 | 7.66E-02 | -3.85E-02 | 7.77E-03 | 0 |
| 23 | -67.4 | -3.4E-02 | 2.83E-02 | -6.25E-02 | 5.7E-02 | -2.33E-02 | 3.94E-03 | 0 |
| 24 | -34.3 | -5.8E-02 | 5.22E-02 | -6.55E-02 | 5.22E-02 | -1.87E-02 | 2.42E-03 | 0 |
| 25 | -0.883 | -5.18E-02 | 3.59E-02 | -5.05E-02 | 4.33E-02 | -1.51E-02 | 1.82E-03 | 0 |
| 26 | -5.26 | -2.1E-02 | -3.18E-02 | 2.75E-02 | 3.92E-03 | -7.41E-03 | 2.07E-03 | -1.84E-04 |
| 27 | -0.826 | 4.59E-02 | -6.11E-02 | 5.3E-02 | -2.35E-02 | 6.03E-03 | -8.15E-04 | 4.38E-05 |
| 28 | -7.07 | 2.55E-02 | -3.47E-02 | 1.41E-02 | -3.26E-03 | 3.7E-04 | -1.55E-05 | -2.75E-08 |
| 29 | -6.66 | 2.76E-02 | -3.97E-02 | 1.66E-02 | -3.96E-03 | 5.5E-04 | -4.11E-05 | 1.27E-06 |
| 30 | -12.5 | -7.53E-02 | 7.2E-03 | 4.36E-03 | -1.24E-03 | 1.4E-04 | -7.44E-06 | 1.55E-07 |
| 31 | 0.204 | -6.63E-02 | 9.97E-03 | 7.56E-04 | -4.48E-04 | 5.8E-05 | -3.23E-06 | 6.7E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3544 | mm | 0.0241 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.3544, calculated 1.3773: the indices are printed with two
  decimals only.
- Sign corrected: A6 of surface 12 (0.647 printed, -0.647 taken). The same lens surfaces stand, some
  of them scaled or turned round, in other embodiments of this patent and of US12638664B2 with the
  other sign, and with it the light on the axis comes together.
- The column "Radius of curvature" of this table holds the curvature, 1 / radius, in 1/mm. The radii
  here are calculated from it. With the numbers taken as radii the light does not get through the
  lens; as curvatures they give the printed focal length.
- The printed numerical aperture is 0.176 and the printed Airy radius 5.998 µm. They do not fit
  together: with 0.61 × wavelength / NA the radius belongs to an NA of 0.060 at the image.
- The patent gives a magnification of 1×. The table gives -2.06, so the printed one is not used as
  an expected value.
- With the printed image distance of 0.294 the image is out of focus on the axis: paraxial rays meet
  0.568 behind the last surface. The best focus at the printed aperture is 0.657 behind it, with a
  path difference of 0.04 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

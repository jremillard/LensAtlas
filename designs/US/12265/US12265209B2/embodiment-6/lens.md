# Microscope built into a smartphone, 1x, embodiment 6

- lens: US12265209B2/embodiment-6
- source: US12265209B2
- example: Sixth embodiment, Tables 6A and 6B, in text.md
- type: microscope system
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.35
- numerical_aperture: 0.103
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

- Object at a distance of 0.176 from surface 1.
- Stop: surface 13.
- Aperture: numerical aperture 0.103.
- Half field: 21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.075 | 1.52 / 64.1 | cover plate |
| 2 | infinity | 0.3 | air |  |
| 3 | -1.6779 | 0.25 | 1.54 / 56.2 | first lens of the microscope part, asphere |
| 4 | 1.8692 | 0.335 | air | asphere |
| 5 | 0.86207 | 0.445 | 1.54 / 56.2 | asphere |
| 6 | 1.8657 | 0.225 | air | asphere |
| 7 | 2.681 | 0.245 | 1.63 / 23.4 | asphere |
| 8 | 3.9062 | 0.26 | air | asphere |
| 9 | -1.5649 | 0.15 | 1.63 / 23.4 | asphere |
| 10 | 38.911 | 0.065 | air | asphere |
| 11 | 6.4516 | 0.495 | 1.54 / 56.2 | asphere |
| 12 | -0.93458 | 0.175 | air | asphere |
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
| 25 | infinity | 0.389 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -21.4 | 2.34E-01 | -1.58E-01 | 8.75E-02 | -3.19E-02 | 9.02E-03 | -1.54E-03 | 0 |
| 4 | -2.03 | 2.83E-01 | -3.01E-01 | 5.21E-02 | 7.44E-02 | -5.49E-02 | 1.17E-02 | 0 |
| 5 | -3.57 | 2.87E-01 | -3.31E-01 | 2.62E-01 | -1.85E-01 | 6.69E-03 | 6.12E-03 | 0 |
| 6 | 0.307 | 6.83E-02 | -8.54E-02 | 8.8E-02 | -2.25E-02 | -1.84E-01 | -2.37E-03 | 0 |
| 7 | 2.99 | 1.81E-01 | -9.73E-02 | -2.81E-01 | 1.37E-01 | 2.99E-01 | -8.68E-01 | 0 |
| 8 | 8.25 | 3.46E-01 | 1.29E-01 | -2.01E+00 | 1.92E+00 | 1.82E+01 | -6.25E+01 | 0 |
| 9 | -2.3 | -1.81E-01 | -1.74E+00 | 4.21E+00 | -1.24E+01 | 2.5E+00 | -2.41E+00 | 0 |
| 10 | -30 | -6.62E-02 | -1.34E+00 | 3.4E+00 | 3.53E+00 | -1.96E+01 | -6.02E-01 | 0 |
| 11 | -30 | -3.58E-02 | -1.9E-01 | 2.68E-01 | 4.47E+00 | 1.02E+01 | -5.66E+01 | 0 |
| 12 | 0.0861 | 2.95E-02 | 3.66E-02 | 3.74E-01 | -3.4E-01 | -7.22E-01 | 5.84E+00 | 0 |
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
| f | focal length |  | 1.4572 | mm | 0.0182 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.4572, calculated 1.4746: the indices are printed with two
  decimals only.
- Sign corrected: A16 of surface 14 (0.251 printed, -0.251 taken). The same lens surfaces stand,
  some of them scaled or turned round, in other embodiments of this patent and of US12638664B2 with
  the other sign.
- The column "Radius of curvature" of this table holds the curvature, 1 / radius, in 1/mm. The radii
  here are calculated from it. With the numbers taken as radii the light does not get through the
  lens; as curvatures they give the printed focal length.
- The numerical aperture 0.103 is the one at the image: with it the printed Airy radius of 3.487 µm
  follows (0.61 × wavelength / NA).
- The patent gives a magnification of 1×. The table gives -1.35, so the printed one is not used as
  an expected value.
- With the printed image distance of 0.389 the image is out of focus on the axis: paraxial rays meet
  0.503 behind the last surface. The best focus at the printed aperture is 0.493 behind it, with a
  path difference of 0.02 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

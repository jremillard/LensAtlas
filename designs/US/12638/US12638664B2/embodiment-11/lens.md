# Microscope built into a smartphone, 2x, embodiment 11

- lens: US12638664B2/embodiment-11
- source: US12638664B2
- example: Eleventh embodiment, Tables 11A and 11B, in text.md
- type: microscope system
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -2.0
- numerical_aperture: 0.044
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

- Object at a distance of 0.259 from surface 1.
- Stop: surface 17.
- Aperture: numerical aperture 0.044.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | 1.52 / 64.2 | cover plate |
| 2 | infinity | 0.1 | air |  |
| 3 | -0.97 | 0.25 | 1.53 / 56.2 | first lens of the microscope part, asphere |
| 4 | 1.38 | 0.053 | air | asphere |
| 5 | 1.14 | 0.302 | 1.53 / 56.2 | asphere |
| 6 | -1.64 | 0.0125 | air | asphere |
| 7 | 1.23 | 0.154 | 1.64 / 23.9 | asphere |
| 8 | 0.862 | 0.24 | air | asphere |
| 9 | -140 | 0.15 | 1.53 / 56.2 | asphere |
| 10 | -3.57 | 0.02 | air | asphere |
| 11 | 7.39 | 0.244 | 1.53 / 56.2 | asphere |
| 12 | -5.75 | 0.152 | air | asphere |
| 13 | -0.636 | 0.14 | 1.64 / 23.9 | asphere |
| 14 | -1.16 | 0.022 | air | asphere |
| 15 | 4.19 | 0.353 | 1.53 / 56.2 | asphere |
| 16 | -1.06 | 0.259 | air | asphere |
| 17 | infinity | 0.25 | air | aperture stop |
| 18 | 1.69 | 0.523 | 1.54 / 55.9 | asphere |
| 19 | 47.7 | 0.036 | air | asphere |
| 20 | 3.04 | 0.24 | 1.64 / 23.3 | asphere |
| 21 | 1.69 | 0.38 | air | asphere |
| 22 | 7.91 | 0.274 | 1.54 / 55.9 | asphere |
| 23 | 4.95 | 0.186 | air | asphere |
| 24 | -205 | 0.36 | 1.54 / 55.9 | asphere |
| 25 | -2.49 | 0.347 | air | asphere |
| 26 | -0.818 | 0.3 | 1.64 / 23.3 | asphere |
| 27 | -1.15 | 0.072 | air | asphere |
| 28 | 2.29 | 1.23 | 1.54 / 55.9 | asphere |
| 29 | 1.95 | 0.5 | air | asphere |
| 30 | infinity | 0.3 | 1.52 / 64.2 | filter plate |
| 31 | infinity | 0.449 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -18.2 | 2.57E-01 | -1.64E-01 | 1.01E-01 | 5.8E-03 | -9.48E-03 | -5.27E-03 | 1.53E-04 |
| 4 | -3.71 | 2.09E-02 | -4.75E-02 | -1.57E-02 | -1.92E-02 | 5.39E-03 | 1.46E-02 | -6.15E-03 |
| 5 | -25.8 | -4.24E-01 | 1.32E+00 | -4.99E-01 | -7.27E-01 | 5.6E-01 | 0 | 0 |
| 6 | -13.2 | 7.84E-01 | -8.21E-01 | 2.36E+00 | -6.5E-01 | -1.83E+00 | 0 | 0 |
| 7 | -1.8 | 9.03E-02 | -4.51E-01 | 9.17E-01 | 1.43E-01 | -9.64E-01 | 0 | 0 |
| 8 | 0.724 | -1.8E+00 | 5.21E+00 | -1.09E+01 | 9.62E+00 | 6.39E+00 | -1.96E+01 | 0 |
| 9 | 0 | 3.31E-01 | 1.54E+00 | 4.07E-01 | -2.2E+01 | 3.94E+01 | -4.57E+01 | -7.14E-02 |
| 10 | 0 | 7.79E-01 | 9.25E-01 | -5.06E-01 | -2E+01 | 2.99E+01 | -1.3E-07 | -3.21E-08 |
| 11 | 0 | 8.26E-02 | 4.33E-01 | -2.21E+00 | 4.54E+00 | 1.52E+01 | 7.26E-08 | -2.01E-08 |
| 12 | 41.8 | -4.83E-01 | 7.31E-01 | -2.99E+00 | 1.88E+01 | -5.73E+01 | 8.79E+01 | 2.65E-01 |
| 13 | -3.68 | -6.86E-03 | -5.47E-02 | -3.21E+00 | 1.27E+01 | -1.79E+01 | -2.59E+00 | 1.92E-03 |
| 14 | -13.4 | 7.62E-02 | 5.88E-01 | -2.71E+00 | 1.49E+00 | 6.5E+00 | -3.41E+00 | -1.65E-02 |
| 15 | 0 | -3.3E-01 | 5.07E-01 | 4.88E-01 | -2.25E+00 | -1.53E+00 | 1.06E+01 | 0 |
| 16 | -0.261 | -2.6E-02 | 1.63E-02 | 4.35E-01 | 6.1E-01 | -5.99E+00 | 1.03E+01 | 0 |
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
| f | focal length |  | 1.1388 | mm | 0.0215 | printed | text |
| magnification | lateral magnification |  | -2 |  | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.1388, calculated 1.1593: the indices are printed with two
  decimals only; `magnification` is printed as a round number, 2×, calculated -2.011.
- The numerical aperture 0.044 is the one at the image: with it the printed Airy radius of 8.205 µm
  follows (0.61 × wavelength / NA).
- With the printed image distance of 0.449 the image is out of focus on the axis: paraxial rays meet
  0.466 behind the last surface. The best focus at the printed aperture is 0.497 behind it, with a
  path difference of 0.01 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Microscope built into a smartphone, 4x, embodiment 8

- lens: US12638664B2/embodiment-8
- source: US12638664B2
- example: Eighth embodiment, Tables 8A and 8B, in text.md
- type: microscope system
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -4.0
- numerical_aperture: 0.027
- wavelength_um: 0.5876
- reading: AI

## Description

A complete small microscope for a smartphone, for Revolteq Technologies Private Limited, from the
patent "Inbuilt microscopy with light guiding elements for smartphone and other devices". The
specimen lies just outside the cover plate. A first group of plastic lenses in front of the stop and
the lenses of a phone camera behind it make a picture on the sensor, 4 times as large by the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.0415 from surface 1.
- Stop: surface 13.
- Aperture: numerical aperture 0.027.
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
| 12 | -0.59524 | 0.0235 | air | asphere |
| 13 | infinity | 0.241 | air | aperture stop |
| 14 | 1.8692 | 0.99 | 1.54 / 56.2 | asphere |
| 15 | -12.87 | 0.03 | air | asphere |
| 16 | -77.519 | 0.3 | 1.63 / 23.4 | asphere |
| 17 | 3.1348 | 0.52 | air | asphere |
| 18 | -7.8125 | 0.49 | 1.63 / 23.4 | asphere |
| 19 | -5.3763 | 0.45 | air | asphere |
| 20 | -3.7313 | 0.89 | 1.54 / 56.2 | asphere |
| 21 | -1.7271 | 0.67 | air | asphere |
| 22 | -3.7453 | 0.5 | 1.54 / 56.2 | asphere |
| 23 | 3.3557 | 0.6 | air | asphere |
| 24 | infinity | 0.15 | 1.52 / 64.1 | filter plate |
| 25 | infinity | 0.575 | air |  |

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
| 14 | 0.0861 | -3.69E-03 | -1.14E-03 | -2.92E-03 | 6.64E-04 | 3.53E-04 | -7.12E-04 | 0 |
| 15 | -30 | 4.47E-03 | 5.94E-03 | -2.09E-03 | -8.74E-03 | -4.98E-03 | 6.91E-03 | 0 |
| 16 | -30 | 8.27E-03 | 4.19E-02 | -2.66E-02 | -6.9E-03 | 9.56E-03 | 7.35E-05 | 0 |
| 17 | -2.3 | 2.27E-02 | 5.44E-02 | -3.29E-02 | 2.42E-02 | -1.22E-03 | 2.94E-04 | 0 |
| 18 | 8.25 | -4.32E-02 | -4.03E-03 | 1.57E-02 | -3.75E-03 | -8.88E-03 | 7.63E-03 | 0 |
| 19 | 2.99 | -2.26E-02 | 3.04E-03 | 2.19E-03 | -2.68E-04 | -1.46E-04 | 1.06E-04 | 0 |
| 20 | 0.307 | -8.54E-03 | 2.67E-03 | -6.87E-04 | 4.38E-05 | 8.97E-05 | 2.9E-07 | 0 |
| 21 | -3.57 | -3.59E-02 | 1.03E-02 | -2.05E-03 | 3.62E-04 | -3.27E-06 | -7.47E-07 | 0 |
| 22 | -2.03 | -3.54E-02 | 9.4E-03 | -4.07E-04 | -1.45E-04 | 2.68E-05 | -1.43E-06 | 0 |
| 23 | -21.4 | -2.92E-02 | 4.93E-03 | -6.84E-04 | 6.24E-05 | -4.4E-06 | 1.88E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.83553 | mm | 0.0198 | printed | text |
| magnification | lateral magnification |  | -4 |  | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 0.83553, calculated 0.8544: the indices are printed with two
  decimals only; `magnification` is printed as a round number, 4×, calculated -4.033.
- The column "Radius of curvature" of this table holds the curvature, 1 / radius, in 1/mm. The radii
  here are calculated from it. With the numbers taken as radii the light does not get through the
  lens; as curvatures they give the printed focal length.
- The numerical aperture 0.027 is the one at the image: with it the printed Airy radius of 13.44 µm
  follows (0.61 × wavelength / NA).
- With the printed image distance of 0.575 the image is out of focus on the axis: paraxial rays meet
  0.981 behind the last surface. The best focus at the printed aperture is 1.007 behind it, with a
  path difference of 0.01 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

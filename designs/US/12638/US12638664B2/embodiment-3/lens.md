# Microscope built into a smartphone, 5x, embodiment 3

- lens: US12638664B2/embodiment-3
- source: US12638664B2
- example: Third embodiment, Tables 3A and 3B, in text.md
- type: microscope system
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -5.0
- numerical_aperture: 0.025
- wavelength_um: 0.5876
- reading: AI

## Description

A complete small microscope for a smartphone, for Revolteq Technologies Private Limited, from the
patent "Inbuilt microscopy with light guiding elements for smartphone and other devices". The
specimen lies just outside the cover plate. A first group of plastic lenses in front of the stop and
the lenses of a phone camera behind it make a picture on the sensor, 5 times as large by the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.223 from surface 1.
- Stop: surface 11.
- Aperture: numerical aperture 0.025.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.105 | 1.517 / 64.2 | cover plate |
| 2 | infinity | 0.134 | air |  |
| 3 | -0.284 | 0.154 | 1.535 / 56 | first lens of the microscope part, asphere |
| 4 | -0.409 | 0.0371 | air | asphere |
| 5 | 1.04 | 0.293 | 1.544 / 56.1 |  |
| 6 | -2.41 | 0.0128 | air | asphere |
| 7 | 0.837 | 0.145 | 1.635 / 23.9 | asphere |
| 8 | 0.365 | 0.125 | air | asphere |
| 9 | 1.03 | 0.237 | 1.544 / 56.1 | asphere |
| 10 | -0.75 | 0.05 | air | asphere |
| 11 | infinity | 0.1 | air | aperture stop |
| 12 | 1.87 | 0.99 | 1.545 / 56.2 | asphere |
| 13 | -12.9 | 0.1 | air | asphere |
| 14 | -77.8 | 0.3 | 1.632 / 23.4 | asphere |
| 15 | 3.13 | 0.52 | air | asphere |
| 16 | -7.8 | 0.49 | 1.632 / 23.4 | asphere |
| 17 | -5.36 | 0.45 | air | asphere |
| 18 | -3.73 | 0.89 | 1.545 / 56.2 | asphere |
| 19 | -1.73 | 0.67 | air | asphere |
| 20 | -3.74 | 0.5 | 1.545 / 56.2 | asphere |
| 21 | 3.35 | 0.6 | air | asphere |
| 22 | infinity | 0.15 | 1.516 / 64.1 | filter plate |
| 23 | infinity | 0.384 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -2.61 | 5.19E+00 | -1.99E+01 | 4.74E+01 | -4.44E+01 | -2.1E+01 | 5.62E+01 | 1.06E+01 |
| 4 | -4.64 | 5.47E+00 | 4.02E+00 | -9.87E+01 | 2.69E+02 | 1.06E+02 | -1.04E+03 | 1.42E+03 |
| 6 | -37.9 | -5.3E-01 | 8.82E+00 | -4.06E+01 | 3.65E+01 | 3.73E+02 | 6.59E+02 | -8.41E+03 |
| 7 | 1.73 | 6.12E-03 | -5E+01 | 8.55E+01 | 5.05E+02 | -2.14E+03 | -6.5E+03 | 3.99E+04 |
| 8 | -0.819 | 6.16E-01 | -6.39E+01 | -2.31E+01 | 1.36E+03 | 5.06E+03 | -4.76E+04 | -1.36E+04 |
| 9 | 7.23 | 3.72E+00 | 7.95E+00 | 1.26E+00 | -1.62E+03 | 1.2E+04 | 3.54E+04 | 0 |
| 10 | -2.2 | 1.15E+00 | 2.31E+01 | -1.39E+01 | 3.36E+03 | -6.05E+03 | 8.71E+04 | 0 |
| 12 | 0.0861 | -3.69E-03 | -1.14E-03 | -2.92E-03 | 6.64E-04 | 3.53E-04 | -7.12E-04 | 0 |
| 13 | -30 | 4.47E-03 | 5.94E-03 | -2.09E-03 | -8.74E-03 | -4.98E-03 | 6.91E-03 | 0 |
| 14 | -30 | 8.27E-03 | 4.19E-02 | -2.66E-02 | -6.9E-03 | 9.56E-03 | 7.35E-05 | 0 |
| 15 | -2.3 | 2.27E-02 | 5.44E-02 | -3.29E-02 | 2.42E-02 | -1.22E-03 | 2.94E-04 | 0 |
| 16 | 8.25 | -4.32E-02 | -4.03E-03 | 1.57E-02 | -3.75E-03 | -8.88E-03 | 7.63E-03 | 0 |
| 17 | 2.99 | -2.26E-02 | 3.04E-03 | 2.19E-03 | -2.68E-04 | -1.46E-04 | 1.06E-04 | 0 |
| 18 | 0.307 | -8.54E-03 | 2.67E-03 | -6.87E-04 | 4.38E-05 | 8.97E-05 | 2.9E-07 | 0 |
| 19 | -3.57 | -3.59E-02 | 1.03E-02 | -2.05E-03 | 3.62E-04 | -3.27E-06 | -7.47E-07 | 0 |
| 20 | -2.03 | -3.54E-02 | 9.4E-03 | -4.07E-04 | -1.45E-04 | 2.68E-05 | -1.43E-06 | 0 |
| 21 | -21.4 | -2.92E-02 | 4.93E-03 | -6.84E-04 | 6.24E-05 | -4.4E-06 | 1.88E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.6176 | mm | 0.0025 | printed | text |
| magnification | lateral magnification |  | -5 |  | 0.24 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `magnification` is printed as a round number, 5×, calculated -5.229.
- The numerical aperture 0.025 is the one at the image: with it the printed Airy radius of 14.74 µm
  follows (0.61 × wavelength / NA).
- With the printed image distance of 0.384 the image is out of focus on the axis: paraxial rays meet
  0.409 behind the last surface. The best focus at the printed aperture is 0.496 behind it, with a
  path difference of 0.01 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

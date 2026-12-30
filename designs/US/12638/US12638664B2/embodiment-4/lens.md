# Microscope built into a smartphone, 6x, embodiment 4

- lens: US12638664B2/embodiment-4
- source: US12638664B2
- example: Fourth embodiment, Tables 4A and 4B, in text.md
- type: microscope system
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -6.0
- numerical_aperture: 0.024
- wavelength_um: 0.5876
- reading: AI

## Description

A complete small microscope for a smartphone, for Revolteq Technologies Private Limited, from the
patent "Inbuilt microscopy with light guiding elements for smartphone and other devices". The
specimen lies just outside the cover plate. A first group of plastic lenses in front of the stop and
the lenses of a phone camera behind it make a picture on the sensor, 6 times as large by the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.223 from surface 1.
- Stop: surface 11.
- Aperture: numerical aperture 0.024.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.105 | 1.5167 / 64.2 | cover plate |
| 2 | infinity | 0.134 | air |  |
| 3 | -0.284 | 0.154 | 1.5348 / 56.0 | first lens of the microscope part, asphere |
| 4 | -0.409 | 0.0371 | air | asphere |
| 5 | 1.04 | 0.293 | 1.5441 / 56.1 |  |
| 6 | -2.41 | 0.0128 | air | asphere |
| 7 | 0.837 | 0.145 | 1.6355 / 23.9 | asphere |
| 8 | 0.365 | 0.125 | air | asphere |
| 9 | 1.03 | 0.237 | 1.5441 / 56.1 | asphere |
| 10 | -0.75 | 0.05 | air | asphere |
| 11 | infinity | 0.05 | air | aperture stop |
| 12 | 2.37 | 0.644 | 1.544 / 55.9 | asphere |
| 13 | 50 | 0.232 | air | asphere |
| 14 | 7.37 | 0.432 | 1.632 / 23.4 | asphere |
| 15 | 2.69 | 0.908 | air | asphere |
| 16 | -13.4 | 1.34 | 1.544 / 55.9 | asphere |
| 17 | -4.61 | 0.9 | air | asphere |
| 18 | 6.26 | 0.55 | 1.544 / 55.9 | asphere |
| 19 | 100 | 0.444 | air | asphere |
| 20 | 3.23 | 0.55 | 1.544 / 55.9 | asphere |
| 21 | 1.5 | 1 | air | asphere |
| 22 | infinity | 0.3 | 1.517 / 64.2 | filter plate |
| 23 | infinity | 0.166 | air |  |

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
| 12 | 0.034 | 2.51E-03 | 2.31E-03 | -1.13E-03 | -1E-03 | 6.22E-06 | 0 | 0 |
| 13 | -1 | -9.82E-03 | 1.24E-02 | -5.75E-03 | 2E-03 | 0 | 0 | 0 |
| 14 | -20 | -3.58E-02 | 2.28E-02 | -7.3E-03 | 6.74E-04 | 0 | 0 | 0 |
| 15 | -4.45 | -1.99E-03 | 1.86E-02 | -5.59E-03 | 1.34E-03 | 0 | 0 | 0 |
| 16 | -1 | -2.42E-02 | 2.78E-03 | -3.13E-03 | 9.15E-04 | -3.87E-06 | -8.79E-05 | 2.24E-05 |
| 17 | 3.1 | -2.61E-02 | 5.44E-03 | -1.22E-03 | 1.19E-04 | 0 | 0 | 0 |
| 18 | -1.99 | -1.68E-03 | -1.65E-03 | -1.33E-04 | 7.52E-07 | 1.66E-06 | 0 | 0 |
| 19 | -1 | 2.94E-02 | -7.09E-03 | 5.71E-04 | -1.52E-05 | -1.86E-07 | 0 | 0 |
| 20 | -20 | -4.34E-02 | 6.34E-03 | -3.54E-04 | 7.34E-06 | 0 | 0 | 0 |
| 21 | -4.76 | -3E-02 | 4.67E-03 | -5.28E-04 | 2.15E-05 | 8.04E-07 | -5.49E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.677 | mm | 0.0027 | printed | text |
| magnification | lateral magnification |  | -6 |  | 0.069 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `magnification` is printed as a round number, 6×, calculated -5.934.
- The printed numerical aperture is 0.024 and the printed Airy radius 8.28 µm. They do not fit
  together: with 0.61 × wavelength / NA the radius belongs to an NA of 0.043 at the image.
- With the printed image distance of 0.166 the image is out of focus on the axis: paraxial rays meet
  0.222 behind the last surface. The best focus at the printed aperture is 0.351 behind it, with a
  path difference of 0.01 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

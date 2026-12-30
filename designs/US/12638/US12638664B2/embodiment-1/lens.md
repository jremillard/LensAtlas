# Microscope built into a smartphone, 1x, embodiment 1

- lens: US12638664B2/embodiment-1
- source: US12638664B2
- example: First embodiment, Tables 1A and 1B, in text.md
- type: microscope system
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.072
- wavelength_um: 0.5876
- reading: AI

## Description

A complete small microscope for a smartphone, for Revolteq Technologies Private Limited, from the
patent "Inbuilt microscopy with light guiding elements for smartphone and other devices". The
specimen lies just outside the cover plate. A first group of plastic lenses in front of the stop and
the lenses of a phone camera behind it make a picture on the sensor, 1 times as large by the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.35 from surface 1.
- Stop: surface 9.
- Aperture: numerical aperture 0.072.
- Half field: 12.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.52 / 64.2 | cover plate |
| 2 | infinity | 1.3 | air |  |
| 3 | 13.1 | 1.35 | 1.53 / 55.8 | first lens of the microscope part, asphere |
| 4 | -1.8 | 0.133 | air | asphere |
| 5 | 1.02 | 0.345 | 1.63 / 23.4 | asphere |
| 6 | 0.508 | 0.967 | air | asphere |
| 7 | 1.28 | 1.03 | 1.52 / 52.2 | asphere |
| 8 | 5.2 | 0.321 | air | asphere |
| 9 | infinity | 0.321 | air | aperture stop |
| 10 | 2.51 | 0.375 | 1.54 / 55.9 | asphere |
| 11 | -40.7 | 0.577 | air | asphere |
| 12 | -3.85 | 0.315 | 1.63 / 23.4 | asphere |
| 13 | -7.23 | 0.378 | air | asphere |
| 14 | -1.54 | 0.684 | 1.53 / 55.8 | asphere |
| 15 | -1.25 | 0.05 | air | asphere |
| 16 | 2.26 | 0.301 | 1.61 / 25.6 | asphere |
| 17 | 1.29 | 0.05 | air | asphere |
| 18 | 1 | 0.627 | 1.53 / 55.8 | asphere |
| 19 | 1.22 | 0.999 | air | asphere |
| 20 | infinity | 0.21 | 1.52 / 66.2 | filter plate |
| 21 | infinity | 0.584 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | -4.12E-02 | 2.63E-03 | 4.19E-04 | 1.2E-04 | -4.67E-05 | 3.66E-06 | 0 |
| 4 | -11.8 | -1.67E-02 | 6.93E-04 | 7.12E-04 | -4.52E-05 | -1.63E-05 | 2E-06 | 0 |
| 5 | -2.89 | 9.75E-03 | -2.08E-02 | 4.82E-03 | -1.19E-04 | -5.03E-04 | 6.8E-05 | 0 |
| 6 | -1.8 | 1.88E-02 | -5.61E-02 | -2.05E-03 | 6.31E-03 | -1.14E-03 | 4.56E-05 | 0 |
| 7 | -0.474 | 1.88E-02 | 3.54E-02 | -1.29E-02 | -2.61E-02 | 2.57E-02 | 1.48E-02 | -1.41E-02 |
| 8 | -1 | 8.3E-02 | 1.38E-01 | -1.38E-01 | 6.39E-02 | 5.54E-01 | -6.03E-01 | 0 |
| 10 | -3.68 | -1.01E-02 | -3.5E-02 | -4.32E-02 | -2.66E-02 | -8.27E-02 | -7.3E-04 | -7.67E-04 |
| 11 | 0.998 | -6.52E-02 | -5.42E-02 | -2.91E-02 | -2.16E-02 | -5.21E-02 | -1.58E-03 | 3.53E-03 |
| 12 | 0.986 | -4.97E-02 | -1.77E-02 | 9.96E-03 | -1.49E-02 | 2.49E-02 | 1.86E-04 | -1.65E-03 |
| 13 | -82.8 | 1.27E-02 | -6.84E-03 | 1.32E-03 | 5.84E-04 | 7.57E-04 | -7.62E-05 | 1E-04 |
| 14 | -8.37 | -2.27E-02 | 2.47E-02 | -7.5E-03 | -3.85E-04 | -6.53E-04 | 1.71E-05 | 1.08E-04 |
| 15 | -1.34 | -9.85E-03 | 2.86E-03 | -4.76E-05 | 7.39E-04 | 2.11E-04 | 8.69E-05 | 0 |
| 16 | -9.9 | -1.42E-02 | 1.42E-03 | -2.18E-04 | -9.9E-07 | -1.03E-06 | -1.19E-07 | 0 |
| 17 | -5.46 | -1.33E-02 | 4.86E-04 | -4.64E-05 | 4.29E-06 | 2.36E-07 | 1.17E-08 | 0 |
| 18 | -3.57 | -1.76E-02 | -2.75E-04 | 3.04E-05 | 3.56E-06 | 5.05E-07 | 0 | 0 |
| 19 | -4.04 | -2.1E-02 | 4.74E-04 | -2.86E-05 | -4.14E-06 | -4.18E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.232 | mm | 0.018 | printed | text |
| magnification | lateral magnification |  | -1 |  | 0.139 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 3.232, calculated 3.2491: the indices are printed with two
  decimals only; `magnification` is printed as a round number, 1×, calculated -0.868.
- The numerical aperture 0.072 is the one at the image: with it the printed Airy radius of 4.767 µm
  follows (0.61 × wavelength / NA).
- With the printed image distance of 0.584 the image is out of focus on the axis: paraxial rays meet
  0.655 behind the last surface. The best focus at the printed aperture is 0.657 behind it, with a
  path difference of 0.00 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

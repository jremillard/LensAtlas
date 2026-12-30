# Microscope built into a smartphone, 1.6x, embodiment 10

- lens: US12638664B2/embodiment-10
- source: US12638664B2
- example: Tenth embodiment, Tables 10A and 10B, in text.md
- type: microscope system
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.6
- numerical_aperture: 0.042
- wavelength_um: 0.5876
- reading: AI

## Description

A complete small microscope for a smartphone, for Revolteq Technologies Private Limited, from the
patent "Inbuilt microscopy with light guiding elements for smartphone and other devices". The
specimen lies just outside the cover plate. A first group of plastic lenses in front of the stop and
the lenses of a phone camera behind it make a picture on the sensor, 1.6 times as large by the
patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.388 from surface 1.
- Stop: surface 17.
- Aperture: numerical aperture 0.042.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.225 | 1.52 / 64.2 | cover plate |
| 2 | infinity | 0.15 | air |  |
| 3 | -1.45 | 0.375 | 1.53 / 56.2 | first lens of the microscope part, asphere |
| 4 | 2.08 | 0.0795 | air | asphere |
| 5 | 1.71 | 0.452 | 1.53 / 56.2 | asphere |
| 6 | -2.46 | 0.0188 | air | asphere |
| 7 | 1.84 | 0.231 | 1.64 / 23.9 | asphere |
| 8 | 1.29 | 0.359 | air | asphere |
| 9 | -209 | 0.225 | 1.53 / 56.2 | asphere |
| 10 | -5.36 | 0.03 | air | asphere |
| 11 | 11.1 | 0.366 | 1.53 / 56.2 | asphere |
| 12 | -8.62 | 0.228 | air | asphere |
| 13 | -0.953 | 0.21 | 1.64 / 23.9 | asphere |
| 14 | -1.75 | 0.033 | air | asphere |
| 15 | 6.29 | 0.53 | 1.53 / 56.2 | asphere |
| 16 | -1.59 | 0.388 | air | asphere |
| 17 | infinity | 0.25 | air | aperture stop |
| 18 | 1.87 | 0.99 | 1.54 / 56.2 | asphere |
| 19 | -12.9 | 0.1 | air | asphere |
| 20 | -77.8 | 0.3 | 1.63 / 23.4 | asphere |
| 21 | 3.13 | 0.52 | air | asphere |
| 22 | -7.8 | 0.49 | 1.63 / 23.4 | asphere |
| 23 | -5.36 | 0.45 | air | asphere |
| 24 | -3.73 | 0.89 | 1.54 / 56.2 | asphere |
| 25 | -1.73 | 0.67 | air | asphere |
| 26 | -3.74 | 0.5 | 1.54 / 56.2 | asphere |
| 27 | 3.35 | 0.6 | air | asphere |
| 28 | infinity | 0.15 | 1.52 / 64.1 | filter plate |
| 29 | infinity | 0.227 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -18.2 | 7.62E-02 | -2.16E-02 | 5.92E-03 | 1.51E-04 | -1.1E-04 | -2.71E-05 | 3.49E-07 |
| 4 | -3.71 | 6.2E-03 | -6.26E-03 | -9.18E-04 | -4.99E-04 | 6.23E-05 | 7.48E-05 | -1.4E-05 |
| 5 | -25.8 | -1.26E-01 | 1.74E-01 | -2.92E-02 | -1.89E-02 | 6.47E-03 | 0 | 0 |
| 6 | -13.2 | 2.32E-01 | -1.08E-01 | 1.38E-01 | -1.69E-02 | -2.11E-02 | 0 | 0 |
| 7 | -1.8 | 2.68E-02 | -5.93E-02 | 5.36E-02 | 3.71E-03 | -1.11E-02 | 0 | 0 |
| 8 | 0.724 | -5.32E-01 | 6.86E-01 | -6.38E-01 | 2.5E-01 | 7.39E-02 | -1.01E-01 | 0 |
| 9 | 0 | 9.81E-02 | 2.03E-01 | 2.38E-02 | -5.73E-01 | 4.56E-01 | -2.35E-01 | -1.63E-04 |
| 10 | 0 | 2.31E-01 | 1.22E-01 | -2.96E-02 | -5.21E-01 | 3.45E-01 | -6.68E-10 | -7.32E-11 |
| 11 | 0 | 2.45E-02 | 5.71E-02 | -1.29E-01 | 1.18E-01 | 1.75E-01 | 3.73E-10 | -4.59E-11 |
| 12 | 41.8 | -1.43E-01 | 9.62E-02 | -1.75E-01 | 4.89E-01 | -6.63E-01 | 4.52E-01 | 6.06E-04 |
| 13 | -3.68 | -2.03E-03 | -7.21E-03 | -1.88E-01 | 3.3E-01 | -2.07E-01 | -1.33E-02 | 4.38E-06 |
| 14 | -13.4 | 2.26E-02 | 7.74E-02 | -1.59E-01 | 3.86E-02 | 7.51E-02 | -1.75E-02 | -3.77E-05 |
| 15 | 0 | -9.79E-02 | 6.67E-02 | 2.85E-02 | -5.86E-02 | -1.77E-02 | 5.46E-02 | 0 |
| 16 | -0.261 | -7.71E-03 | 2.15E-03 | 2.54E-02 | 1.59E-02 | -6.92E-02 | 5.32E-02 | 0 |
| 18 | 0.0861 | -3.69E-03 | -1.14E-03 | -2.92E-03 | 6.64E-04 | 3.53E-04 | -7.12E-04 | 0 |
| 19 | -30 | 4.47E-03 | 5.94E-03 | -2.09E-03 | -8.74E-03 | -4.98E-03 | 6.91E-03 | 0 |
| 20 | -30 | 8.27E-03 | 4.19E-02 | -2.66E-02 | -6.9E-03 | 9.56E-03 | 7.35E-05 | 0 |
| 21 | -2.3 | 2.27E-02 | 5.44E-02 | -3.29E-02 | 2.42E-02 | -1.22E-03 | 2.94E-04 | 0 |
| 22 | 8.25 | -4.32E-02 | -4.03E-03 | 1.57E-02 | -3.75E-03 | -8.88E-03 | 7.63E-03 | 0 |
| 23 | 2.99 | -2.26E-02 | 3.04E-03 | 2.19E-03 | -2.68E-04 | -1.46E-04 | 1.06E-04 | 0 |
| 24 | 0.307 | -8.54E-03 | 2.67E-03 | -6.87E-04 | 4.38E-05 | 8.97E-05 | 2.9E-07 | 0 |
| 25 | -3.57 | -3.59E-02 | 1.03E-02 | -2.05E-03 | 3.62E-04 | -3.27E-06 | -7.47E-07 | 0 |
| 26 | -2.03 | -3.54E-02 | 9.4E-03 | -4.07E-04 | -1.45E-04 | 2.68E-05 | -1.43E-06 | 0 |
| 27 | -21.4 | -2.92E-02 | 4.93E-03 | -6.84E-04 | 6.24E-05 | -4.4E-06 | 1.88E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.362 | mm | 0.0725 | printed | text |
| magnification | lateral magnification |  | -1.6 |  | 0.199 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.362, calculated 1.4311: the indices are printed with two
  decimals only; `magnification` is printed as a round number, 1.6×, calculated -1.790.
- Misprints corrected: surface 7 is printed 1.64 / 56.2, surface 9 1.53 / 23.9 and surface 11 1.52 /
  56.2. Taken are 1.64 / 23.9, 1.53 / 56.2 and 1.53 / 56.2, as in the eleventh embodiment, whose
  first half is the same one, 1.5 times smaller.
- The numerical aperture 0.042 is the one at the image: with it the printed Airy radius of 8.507 µm
  follows (0.61 × wavelength / NA).
- With the printed image distance of 0.227 the image is out of focus on the axis: paraxial rays meet
  0.508 behind the last surface. The best focus at the printed aperture is 0.523 behind it, with a
  path difference of 0.00 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

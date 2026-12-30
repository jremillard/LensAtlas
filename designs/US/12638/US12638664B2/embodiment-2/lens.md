# Microscope built into a smartphone, 7.8x, embodiment 2

- lens: US12638664B2/embodiment-2
- source: US12638664B2
- example: Second embodiment, Tables 2A and 2B, in text.md
- type: microscope system
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -7.8
- numerical_aperture: 0.015
- wavelength_um: 0.5876
- reading: AI

## Description

A complete small microscope for a smartphone, for Revolteq Technologies Private Limited, from the
patent "Inbuilt microscopy with light guiding elements for smartphone and other devices". The
specimen lies just outside the cover plate. A first group of plastic lenses in front of the stop and
the lenses of a phone camera behind it make a picture on the sensor, 7.8 times as large by the
patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.35 from surface 1.
- Stop: surface 9.
- Aperture: numerical aperture 0.015.
- Half field: 12.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.517 / 64.2 | cover plate |
| 2 | infinity | 1.3 | air |  |
| 3 | 13.1 | 1.35 | 1.53 / 55.8 | first lens of the microscope part, asphere |
| 4 | -1.8 | 0.133 | air | asphere |
| 5 | 1.02 | 0.345 | 1.632 / 23.4 | asphere |
| 6 | 0.508 | 0.967 | air | asphere |
| 7 | 1.28 | 1.03 | 1.522 / 52.2 | asphere |
| 8 | 5.2 | 0.1 | air | asphere |
| 9 | infinity | 0.321 | air | aperture stop |
| 10 | 23 | 10.7 | 1.7433 / 49.2 |  |
| 11 | -23 | 3.2 | 1.8466 / 23.8 |  |
| 12 | 414 | 4.24 | air |  |
| 13 | -7.59 | 5.84 | 1.50914 / 56.4 | asphere |
| 14 | -8.31 | 0.64 | air | asphere |
| 15 | 12.9 | 4.96 | 1.50914 / 56.4 | asphere |
| 16 | 11.3 | 7.2 | air | asphere |
| 17 | infinity | 6.4 | 1.5168 / 64.2 | filter plate |
| 18 | infinity | 6.38 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | -4.12E-02 | 2.63E-03 | 4.19E-04 | 1.2E-04 | -4.67E-05 | 3.66E-06 | 0 |
| 4 | -11.8 | -1.67E-02 | 6.93E-04 | 7.12E-04 | -4.52E-05 | -1.63E-05 | 2E-06 | 0 |
| 5 | -2.89 | 9.75E-03 | -2.08E-02 | 4.82E-03 | -1.19E-04 | -5.03E-04 | 6.8E-05 | 0 |
| 6 | -1.8 | 1.88E-02 | -5.61E-02 | -2.05E-03 | 6.31E-03 | -1.14E-03 | 4.56E-05 | 0 |
| 7 | -0.474 | 1.88E-02 | 3.54E-02 | -1.29E-02 | -2.61E-02 | 2.57E-02 | 1.48E-02 | -1.41E-02 |
| 8 | -1 | 8.3E-02 | 1.38E-01 | -1.38E-01 | 6.39E-02 | 5.54E-01 | -6.03E-01 | 0 |
| 13 | -4.25 | -4.56E-04 | 4.14E-06 | 3.8E-08 | -2.35E-10 | -2.87E-12 | 1.84E-14 | -2.59E-16 |
| 14 | -2.22 | -6.56E-05 | -1.71E-06 | 4.84E-08 | -4.89E-10 | 5.45E-12 | -3.9E-14 | 9.9E-17 |
| 15 | -3.63 | -8.8E-05 | 4.06E-07 | -2.54E-10 | -4.53E-12 | -2.35E-15 | -3.52E-18 | 1.18E-19 |
| 16 | -6.98 | -4.67E-05 | -2.71E-09 | 7.36E-10 | -1.29E-12 | -1.96E-14 | 4.54E-17 | 1.73E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.14 | mm | 0.0348 | printed | text |
| magnification | lateral magnification |  | -7.8 |  | 0.31 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 5.14, calculated 5.1731: the indices are printed with two
  decimals only; `magnification` is printed as a round number, 7.8×, calculated -8.096.
- The numerical aperture 0.015 is the one at the image: with it the printed Airy radius of 23.25 µm
  follows (0.61 × wavelength / NA).
- With the printed image distance of 6.38 the image is out of focus on the axis: paraxial rays meet
  7.895 behind the last surface. The best focus at the printed aperture is 7.147 behind it, with a
  path difference of 0.06 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

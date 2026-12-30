# Microscope built into a smartphone, 1x, embodiment 7

- lens: US12638664B2/embodiment-7
- source: US12638664B2
- example: Seventh embodiment, Tables 7A and 7B, in text.md
- type: microscope system
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.113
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

- Object at a distance of 0.733 from surface 1.
- Stop: surface 13.
- Aperture: numerical aperture 0.113.
- Half field: 13 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.517 / 64.2 | cover plate |
| 2 | infinity | 0.5 | air |  |
| 3 | -1.48 | 0.842 | 1.544 / 56.114 | first lens of the microscope part, asphere |
| 4 | -1.67 | 0.052 | air | asphere |
| 5 | 1.44 | 0.494 | 1.640 / 23.265 | asphere |
| 6 | 0.91 | 0.254 | air | asphere |
| 7 | 1.95 | 0.58 | 1.544 / 56.114 | asphere |
| 8 | 7.92 | 0.409 | air | asphere |
| 9 | -2.72 | 0.23 | 1.640 / 23.265 | asphere |
| 10 | -7.68 | 0.077 | air | asphere |
| 11 | -166 | 0.643 | 1.544 / 56.114 | asphere |
| 12 | -1.69 | 0.493 | air | asphere |
| 13 | infinity | 0.5 | air | aperture stop |
| 14 | 1.69 | 0.403 | 1.544 / 56.114 | asphere |
| 15 | 166 | 0.077 | air | asphere |
| 16 | 7.68 | 0.23 | 1.640 / 23.265 | asphere |
| 17 | 2.72 | 0.409 | air | asphere |
| 18 | -7.92 | 0.58 | 1.544 / 56.114 | asphere |
| 19 | -1.95 | 0.254 | air | asphere |
| 20 | -0.91 | 0.494 | 1.640 / 23.265 | asphere |
| 21 | -1.44 | 0.052 | air | asphere |
| 22 | 1.67 | 0.842 | 1.544 / 56.114 | asphere |
| 23 | 1.48 | 0.5 | air | asphere |
| 24 | infinity | 0.3 | 1.517 / 64.2 | filter plate |
| 25 | infinity | 1.05 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -5.52 | 7.82E-02 | -2.38E-02 | 5.5E-03 | -6.72E-04 | 1.31E-05 | 6.9E-06 | -5.82E-07 |
| 4 | -14.1 | 1.46E-01 | -4.38E-02 | 3.63E-03 | 4.38E-04 | -1.03E-04 | 6.37E-06 | -1.16E-07 |
| 5 | -3.74 | 1.5E-01 | -1.02E-01 | 1.39E-02 | -2.37E-03 | 2.86E-03 | -7.57E-04 | 5.47E-05 |
| 6 | -6.57 | 3.22E-01 | -3.02E-01 | 1.73E-02 | 6.57E-02 | 1.57E-02 | -3.5E-02 | 9.88E-03 |
| 7 | -29.4 | 3.63E-01 | -4.11E-01 | 2.96E-01 | -1.5E-01 | 4.73E-02 | 9.06E-03 | -1.08E-02 |
| 8 | 12.8 | 7.43E-02 | 6.88E-03 | -5.88E-02 | 1.05E-01 | -5.02E-02 | 9.33E-03 | -1.59E-02 |
| 9 | -1.95 | -1.43E-02 | -1.01E-02 | -6E-02 | 1.13E-01 | -8.13E-02 | -1.76E-02 | 1.75E-02 |
| 10 | 0 | 1.74E-02 | 1.77E-02 | -2.22E-02 | 3.67E-02 | 3.22E-02 | -7.15E-02 | 1.85E-02 |
| 11 | 0 | 5.3E-03 | 4.06E-02 | -2.14E-02 | 4.85E-02 | -4.5E-03 | 2.59E-03 | -8.88E-03 |
| 12 | -0.337 | -6.14E-03 | -9.04E-03 | 2.16E-02 | -2.27E-02 | 2.81E-02 | -6.64E-03 | 6.6E-03 |
| 14 | -0.337 | 6.14E-03 | 9.04E-03 | -2.16E-02 | 2.27E-02 | -2.81E-02 | 6.64E-03 | -6.6E-03 |
| 15 | 0 | -5.3E-03 | -4.06E-02 | 2.14E-02 | -4.85E-02 | 4.5E-03 | -2.59E-03 | 8.88E-03 |
| 16 | 0 | -1.74E-02 | -1.77E-02 | 2.22E-02 | -3.67E-02 | -3.22E-02 | 7.15E-02 | -1.85E-02 |
| 17 | -1.95 | 1.43E-02 | 1.01E-02 | 6E-02 | -1.13E-01 | 8.13E-02 | 1.76E-02 | -1.75E-02 |
| 18 | 12.8 | -7.43E-02 | -6.88E-03 | 5.88E-02 | -1.05E-01 | 5.02E-02 | -9.33E-03 | 1.59E-02 |
| 19 | -29.4 | -3.63E-01 | 4.11E-01 | -2.96E-01 | 1.5E-01 | -4.73E-02 | -9.06E-03 | 1.08E-02 |
| 20 | -6.57 | -3.22E-01 | 3.02E-01 | -1.73E-02 | -6.57E-02 | -1.57E-02 | 3.5E-02 | -9.88E-03 |
| 21 | -3.74 | -1.5E-01 | 1.02E-01 | -1.39E-02 | 2.37E-03 | -2.86E-03 | 7.57E-04 | -5.47E-05 |
| 22 | -14.1 | -1.46E-01 | 4.38E-02 | -3.63E-03 | -4.38E-04 | 1.03E-04 | -6.37E-06 | 1.16E-07 |
| 23 | -5.52 | -7.82E-02 | 2.38E-02 | -5.5E-03 | 6.72E-04 | -1.31E-05 | -6.9E-06 | 5.82E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.12 | mm | 0.0143 | printed | text |
| magnification | lateral magnification |  | -1 |  | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 2.12, calculated 2.1337: the indices are printed with two
  decimals only; `magnification` is printed as a round number, 1×, calculated -1.015.
- The numerical aperture 0.113 is the one at the image: with it the printed Airy radius of 3.25 µm
  follows (0.61 × wavelength / NA).
- With the printed image distance of 1.05 the image is out of focus on the axis: paraxial rays meet
  0.974 behind the last surface. The best focus at the printed aperture is 1.053 behind it, with a
  path difference of 0.13 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

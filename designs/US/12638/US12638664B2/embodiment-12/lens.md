# Microscope built into a smartphone, 1x, embodiment 12

- lens: US12638664B2/embodiment-12
- source: US12638664B2
- example: Twelfth embodiment, Tables 12A and 12B, in text.md
- type: microscope system
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.37
- numerical_aperture: 0.066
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

- Object at a distance of 0.083 from surface 1.
- Stop: surface 13.
- Aperture: numerical aperture 0.066.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | 1.52 / 64.2 | cover plate |
| 2 | infinity | 0.5 | air |  |
| 3 | -0.75188 | 0.275 | 1.54 / 55.9 | first lens of the microscope part, asphere |
| 4 | -1.6129 | 0.222 | air | asphere |
| 5 | -50 | 0.275 | 1.54 / 55.9 | asphere |
| 6 | -3.1348 | 0.45 | air | asphere |
| 7 | 2.3041 | 0.671 | 1.54 / 55.9 | asphere |
| 8 | 6.7114 | 0.454 | air | asphere |
| 9 | -1.3459 | 0.216 | 1.63 / 23.4 | asphere |
| 10 | -3.69 | 0.116 | air | asphere |
| 11 | -25 | 0.322 | 1.54 / 55.9 | asphere |
| 12 | -1.1876 | 0.213 | air | asphere |
| 13 | infinity | 0.259 | air | aperture stop |
| 14 | 1.6863 | 0.403 | 1.54 / 56.1 | asphere |
| 15 | 165.84 | 0.077 | air | asphere |
| 16 | 7.6923 | 0.23 | 1.64 / 23.3 | asphere |
| 17 | 2.7174 | 0.409 | air | asphere |
| 18 | -7.9365 | 0.58 | 1.54 / 56.1 | asphere |
| 19 | -1.9531 | 0.254 | air | asphere |
| 20 | -0.90909 | 0.494 | 1.64 / 23.3 | asphere |
| 21 | -1.443 | 0.052 | air | asphere |
| 22 | 1.6667 | 0.842 | 1.54 / 56.1 | asphere |
| 23 | 1.4793 | 0.5 | air | asphere |
| 24 | infinity | 0.3 | 1.517 / 64.2 | filter plate |
| 25 | infinity | 1.05 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.76 | 2.4E-01 | -1.49E-01 | 6.75E-02 | -1.1E-02 | -1.65E-03 | 4.5E-04 | 0 |
| 4 | -20 | 3.47E-01 | -2.03E-01 | 4.53E-02 | -3.76E-03 | 0 | 0 | 0 |
| 5 | -1 | -2.35E-01 | 2.27E-01 | -7.31E-02 | 7.79E-03 | 3.82E-04 | 0 | 0 |
| 6 | -1.99 | 1.34E-02 | 5.28E-02 | 1.71E-02 | -3.85E-04 | -3.4E-03 | 0 | 0 |
| 7 | 3.1 | 2.09E-01 | -1.74E-01 | 1.56E-01 | -6.09E-02 | 0 | 0 | 0 |
| 8 | -1 | 1.93E-01 | -8.9E-02 | 4.01E-01 | -4.69E-01 | 7.93E-03 | 7.2E-01 | -7.34E-01 |
| 9 | -4.45 | 1.59E-02 | -5.96E-01 | 7.15E-01 | -6.86E-01 | 0 | 0 | 0 |
| 10 | -20 | 2.86E-01 | -7.29E-01 | 9.35E-01 | -3.45E-01 | 0 | 0 | 0 |
| 11 | -1 | 7.85E-02 | -3.96E-01 | 7.37E-01 | -1.03E+00 | 0 | 0 | 0 |
| 12 | 0.034 | -2.01E-02 | -7.4E-02 | 1.45E-01 | 5.13E-01 | -1.27E-02 | 0 | 0 |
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
| f | focal length |  | 1.5386 | mm | 0.0258 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.5386, calculated 1.5632: the indices are printed with two
  decimals only.
- The column "Radius of curvature" of this table holds the curvature, 1 / radius, in 1/mm. The radii
  here are calculated from it. With the numbers taken as radii the light does not get through the
  lens; as curvatures they give the printed focal length.
- The numerical aperture 0.066 is the one at the image: with it the printed Airy radius of 5.56 µm
  follows (0.61 × wavelength / NA).
- The patent gives a magnification of 1×. The table gives -1.37, so the printed one is not used as
  an expected value.
- With the printed image distance of 1.05 the image is out of focus on the axis: paraxial rays meet
  1.096 behind the last surface. The best focus at the printed aperture is 1.125 behind it, with a
  path difference of 0.02 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

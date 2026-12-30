# Microscope built into a smartphone, 3x, embodiment 7

- lens: US12265209B2/embodiment-7
- source: US12265209B2
- example: Seventh embodiment, Tables 7A and 7B, in text.md
- type: microscope system
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -3.0
- numerical_aperture: 0.047
- wavelength_um: 0.5876
- reading: AI

## Description

A complete small microscope for a smartphone, for Scopgenx Private Limited, from the patent
"Smartphone and/or other devices with high resolution microscopic features". The specimen lies just
outside the cover plate. A first group of plastic lenses in front of the stop and the lenses of a
phone camera behind it make a picture on the sensor, 3 times as large by the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.0877 from surface 1.
- Stop: surface 13.
- Aperture: numerical aperture 0.047.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0375 | 1.52 / 64.1 | cover plate |
| 2 | infinity | 0.15 | air |  |
| 3 | -0.84034 | 0.125 | 1.54 / 56.2 | first lens of the microscope part, asphere |
| 4 | 0.93458 | 0.168 | air | asphere |
| 5 | 0.43103 | 0.223 | 1.54 / 56.2 | asphere |
| 6 | 0.93458 | 0.113 | air | asphere |
| 7 | 1.3405 | 0.123 | 1.63 / 23.4 | asphere |
| 8 | 1.9493 | 0.13 | air | asphere |
| 9 | -0.78125 | 0.075 | 1.63 / 23.4 | asphere |
| 10 | 19.455 | 0.025 | air | asphere |
| 11 | 3.2154 | 0.248 | 1.54 / 56.2 | asphere |
| 12 | -0.46729 | 0.0877 | air | asphere |
| 13 | infinity | 0.2 | air | aperture stop |
| 14 | 1.6863 | 0.403 | 1.54 / 56.1 | asphere |
| 15 | 165.84 | 0.077 | air | asphere |
| 16 | 7.6923 | 0.23 | 1.64 / 23.4 | asphere |
| 17 | 2.7174 | 0.409 | air | asphere |
| 18 | -7.9365 | 0.58 | 1.54 / 56.1 | asphere |
| 19 | -1.9531 | 0.254 | air | asphere |
| 20 | -0.90909 | 0.494 | 1.64 / 23.4 | asphere |
| 21 | -1.443 | 0.052 | air | asphere |
| 22 | 1.6667 | 0.842 | 1.54 / 56.1 | asphere |
| 23 | 1.4793 | 0.5 | air | asphere |
| 24 | infinity | 0.3 | 1.517 / 64.2 | filter plate |
| 25 | infinity | 1.05 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -21.4 | 1.87E+00 | -5.05E+00 | 1.12E+01 | -1.63E+01 | 1.85E+01 | -1.26E+01 | 0 |
| 4 | -2.03 | 2.26E+00 | -9.62E+00 | 6.67E+00 | 3.81E+01 | -1.12E+02 | 9.59E+01 | 0 |
| 5 | -3.57 | 2.3E+00 | -1.06E+01 | 3.36E+01 | -9.49E+01 | 1.37E+01 | 5.01E+01 | 0 |
| 6 | 0.307 | 5.47E-01 | -2.73E+00 | 1.13E+01 | -1.15E+01 | -3.76E+02 | -1.94E+01 | 0 |
| 7 | 2.99 | 1.44E+00 | -3.11E+00 | -3.59E+01 | 7.02E+01 | 6.12E+02 | -7.11E+03 | 0 |
| 8 | 8.25 | 2.77E+00 | 4.13E+00 | -2.57E+02 | 9.83E+02 | 3.72E+04 | -5.12E+05 | 0 |
| 9 | -2.3 | -1.45E+00 | -5.57E+01 | 5.39E+02 | -6.35E+03 | 5.13E+03 | -1.97E+04 | 0 |
| 10 | -30 | -5.29E-01 | -4.29E+01 | 4.35E+02 | 1.81E+03 | -4.01E+04 | -4.94E+03 | 0 |
| 11 | -30 | -2.86E-01 | -6.08E+00 | 3.42E+01 | 2.29E+03 | 2.09E+04 | -4.64E+05 | 0 |
| 12 | 0.0861 | 2.36E-01 | 1.17E+00 | 4.79E+01 | -1.74E+02 | -1.48E+03 | 4.78E+04 | 0 |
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
| f | focal length |  | 0.89992 | mm | 0.0151 | printed | text |
| magnification | lateral magnification |  | -3 |  | 0.196 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 0.89992, calculated 0.9143: the indices are printed with two
  decimals only; `magnification` is printed as a round number, 3×, calculated -3.187.
- The column "Radius of curvature" of this table holds the curvature, 1 / radius, in 1/mm. The radii
  here are calculated from it. With the numbers taken as radii the light does not get through the
  lens; as curvatures they give the printed focal length.
- The numerical aperture 0.047 is the one at the image: with it the printed Airy radius of 7.673 µm
  follows (0.61 × wavelength / NA).
- With the printed image distance of 1.05 the image is out of focus on the axis: paraxial rays meet
  1.189 behind the last surface. The best focus at the printed aperture is 1.200 behind it, with a
  path difference of 0.01 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Microscope built into a smartphone, 2x, embodiment 10

- lens: US12265209B2/embodiment-10
- source: US12265209B2
- example: Tenth embodiment, Tables 10A and 10B, in text.md
- type: microscope system
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -2.0
- numerical_aperture: 0.052
- wavelength_um: 0.5876
- reading: AI

## Description

A complete small microscope for a smartphone, for Scopgenx Private Limited, from the patent
"Smartphone and/or other devices with high resolution microscopic features". The specimen lies just
outside the cover plate. A first group of plastic lenses in front of the stop and the lenses of a
phone camera behind it make a picture on the sensor, 2 times as large by the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.224 from surface 1.
- Stop: surface 17.
- Aperture: numerical aperture 0.052.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.105 | 1.52 / 64.2 | cover plate |
| 2 | infinity | 0.15 | air |  |
| 3 | -3.0211 | 0.19 | 1.51 / 56.5 | first lens of the microscope part, asphere |
| 4 | 2.3585 | 0.525 | air | asphere |
| 5 | -1.6502 | 0.249 | 1.54 / 56 | asphere |
| 6 | -0.78125 | 0.02 | air | asphere |
| 7 | 0.92593 | 0.185 | 1.61 / 26.9 | asphere |
| 8 | 0.60976 | 0.202 | air | asphere |
| 9 | 2.4752 | 0.303 | 1.54 / 56 | asphere |
| 10 | -8.0645 | 0.119 | air | asphere |
| 11 | -4.2918 | 0.116 | 1.67 / 19.5 | asphere |
| 12 | -9.3458 | 0.233 | air | asphere |
| 13 | -1.0977 | 0.115 | 1.61 / 26.9 | asphere |
| 14 | -1.9194 | 0.02 | air | asphere |
| 15 | -44.444 | 0.392 | 1.54 / 56 | asphere |
| 16 | -1.1521 | 0.224 | air | asphere |
| 17 | infinity | 0.5 | air | aperture stop |
| 18 | 1.8692 | 0.99 | 1.54 / 56.2 | asphere |
| 19 | -12.87 | 0.1 | air | asphere |
| 20 | -77.519 | 0.3 | 1.63 / 23.4 | asphere |
| 21 | 3.1348 | 0.52 | air | asphere |
| 22 | -7.8125 | 0.49 | 1.63 / 23.4 | asphere |
| 23 | -5.3763 | 0.45 | air | asphere |
| 24 | -3.7313 | 0.89 | 1.54 / 56.2 | asphere |
| 25 | -1.7271 | 0.67 | air | asphere |
| 26 | -3.7453 | 0.5 | 1.54 / 56.2 | asphere |
| 27 | 3.3557 | 0.6 | air | asphere |
| 28 | infinity | 0.15 | 1.52 / 64.1 | filter plate |
| 29 | infinity | 0.277 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.204 | 5.3E-01 | -3.19E-01 | -9.68E-02 | 2.3E-01 | -1.19E-01 | 2.64E-02 | -2.19E-03 |
| 4 | -12.5 | 6.03E-01 | -2.3E-01 | -5.58E-01 | 6.37E-01 | -2.86E-01 | 6.1E-02 | -5.07E-03 |
| 5 | -6.66 | -2.21E-01 | 1.27E+00 | -2.13E+00 | 2.03E+00 | -1.13E+00 | 3.37E-01 | -4.18E-02 |
| 6 | -7.07 | -2.04E-01 | 1.11E+00 | -1.8E+00 | 1.67E+00 | -7.59E-01 | 1.27E-01 | 9E-04 |
| 7 | -0.826 | -3.68E-01 | 1.96E+00 | -6.79E+00 | 1.2E+01 | -1.23E+01 | 6.67E+00 | -1.43E+00 |
| 8 | -5.26 | 1.68E-01 | 1.02E+00 | -3.52E+00 | -2.01E+00 | 1.52E+01 | -1.7E+01 | 6.04E+00 |
| 9 | -0.883 | 4.15E-01 | -1.15E+00 | 6.46E+00 | -2.22E+01 | 3.09E+01 | -1.49E+01 | 0 |
| 10 | -34.3 | 4.64E-01 | -1.67E+00 | 8.39E+00 | -2.67E+01 | 3.82E+01 | -1.98E+01 | 0 |
| 11 | -67.4 | 2.72E-01 | -9.05E-01 | 8E+00 | -2.92E+01 | 4.78E+01 | -3.23E+01 | 0 |
| 12 | -99 | 3.45E-01 | -6.47E-01 | 9.97E+00 | -3.92E+01 | 7.88E+01 | -6.37E+01 | 0 |
| 13 | -5.82 | 1.5E-01 | -1.11E+00 | 4.32E+00 | -1.28E+01 | 2.31E+01 | -1.66E+01 | 0 |
| 14 | -5.91 | 8.03E-01 | -3.81E+00 | 1.19E+01 | -2.61E+01 | 3.27E+01 | -1.99E+01 | 0 |
| 15 | 58.2 | 3.4E-01 | -2.11E+00 | 7.57E+00 | -1.45E+01 | 1.48E+01 | -5.86E+00 | 0 |
| 16 | -0.305 | -4.83E-03 | -2.03E-01 | 1.24E+00 | -3.13E+00 | 4.64E+00 | -1.81E+00 | 0 |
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
| f | focal length |  | 1.244 | mm | 0.0309 | printed | text |
| magnification | lateral magnification |  | -2 |  | 0.215 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.244, calculated 1.2734: the indices are printed with two
  decimals only; `magnification` is printed as a round number, 2×, calculated -2.204.
- The conic constants of surfaces 18 to 27 are printed wrong: -2.35, 1, 0.479, 1, -9.88, -1.09,
  -7.55, -5.54, -4.1, -4.1. All other terms are those of surfaces 14 to 23 of the fourth embodiment,
  so its conic constants are taken. The table also has no column for the 16th order; those terms are
  taken from the ninth embodiment, which has the same first eight lenses.
- The column "Radius of curvature" of this table holds the curvature, 1 / radius, in 1/mm. The radii
  here are calculated from it. With the numbers taken as radii the light does not get through the
  lens; as curvatures they give the printed focal length.
- The numerical aperture 0.052 is the one at the image: with it the printed Airy radius of 6.985 µm
  follows (0.61 × wavelength / NA).
- With the printed image distance of 0.277 the image is out of focus on the axis: paraxial rays meet
  0.501 behind the last surface. The best focus at the printed aperture is 0.579 behind it, with a
  path difference of 0.02 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

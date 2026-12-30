# Microscope built into a smartphone, 3x, embodiment 4

- lens: US12265209B2/embodiment-4
- source: US12265209B2
- example: Fourth embodiment, Tables 4A and 4B, in text.md
- type: microscope system
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -3.0
- numerical_aperture: 0.025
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

- Object at a distance of 0.249 from surface 1.
- Stop: surface 13.
- Aperture: numerical aperture 0.025.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.105 | 1.52 / 64.2 | cover plate |
| 2 | infinity | 0.501 | air |  |
| 3 | -0.58824 | 0.23 | 1.53 / 55.8 | first lens of the microscope part, asphere |
| 4 | -0.47393 | 0.12 | air | asphere |
| 5 | -0.48077 | 0.187 | 1.53 / 55.8 | asphere |
| 6 | -0.72993 | 0.025 | air | asphere |
| 7 | 0.65359 | 0.292 | 1.53 / 55.8 | asphere |
| 8 | 0.78125 | 0.192 | air | asphere |
| 9 | 11.148 | 0.15 | 1.63 / 23.4 | asphere |
| 10 | 1.8349 | 0.21 | air | asphere |
| 11 | 15.244 | 0.202 | 1.54 / 55.9 | asphere |
| 12 | -1.0384 | 0.032 | air | asphere |
| 13 | infinity | 0.186 | air | aperture stop |
| 14 | 1.8692 | 0.99 | 1.54 / 56.2 | asphere |
| 15 | -12.87 | 0.1 | air | asphere |
| 16 | -77.519 | 0.3 | 1.63 / 23.4 | asphere |
| 17 | 3.1348 | 0.52 | air | asphere |
| 18 | -7.8125 | 0.49 | 1.63 / 23.4 | asphere |
| 19 | -5.3763 | 0.45 | air | asphere |
| 20 | -3.7313 | 0.89 | 1.54 / 56.2 | asphere |
| 21 | -1.7271 | 0.67 | air | asphere |
| 22 | -3.7453 | 0.5 | 1.54 / 56.2 | asphere |
| 23 | 3.3557 | 0.6 | air | asphere |
| 24 | infinity | 0.15 | 1.52 / 64.1 | filter plate |
| 25 | infinity | 0.355 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.1 | 1.68E-01 | 5.01E-03 | -5.44E-03 | -4.59E-03 | -5.31E-04 | 0 | 0 |
| 4 | -4.1 | 1.26E-01 | 2.32E-02 | -5.16E-03 | -1.88E-03 | -2.64E-03 | 0 | 0 |
| 5 | -5.54 | 2.11E-01 | -1.21E-01 | 1.09E-01 | -3.56E-02 | -7.38E-04 | 1.27E-03 | 0 |
| 6 | -7.55 | 2.94E-01 | -3.52E-01 | 3.04E-01 | -1.46E-01 | -2.09E-02 | 4.53E-02 | 0 |
| 7 | -1.09 | 3.09E-01 | -1.05E+00 | 3.82E-01 | -5.46E+00 | 1.9E+00 | 6.41E+00 | 0 |
| 8 | -9.88 | 7.94E-01 | -5.19E+00 | 1.13E+01 | -1.18E+01 | 3.77E+01 | -5.34E+01 | -1.12E+02 |
| 9 | 1 | -3.14E-01 | 1.42E+00 | -1.61E-01 | -8.23E+00 | -1.31E+01 | -2.45E+02 | 4.79E+02 |
| 10 | 0.479 | 7.85E-01 | 3.55E+00 | 4.56E+00 | -1.22E+01 | -4.54E+02 | -1.72E+03 | 5.46E+03 |
| 11 | 1 | 9.98E-01 | 4.93E+00 | 3.22E+00 | 7.63E+00 | 5.2E+02 | 2.8E+03 | -5.18E+04 |
| 12 | -2.35 | 1.49E-01 | 2.61E+00 | 9.55E+00 | 5.65E+01 | 1.28E+02 | 9.01E+02 | 8.23E+03 |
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
| f | focal length |  | 1.0221 | mm | 0.0043 | printed | text |
| magnification | lateral magnification |  | -3 |  | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.0221, calculated 1.0262: the indices are printed with two
  decimals only; `magnification` is printed as a round number, 3×, calculated -3.029.
- The column "Radius of curvature" of this table holds the curvature, 1 / radius, in 1/mm. The radii
  here are calculated from it. With the numbers taken as radii the light does not get through the
  lens; as curvatures they give the printed focal length.
- The numerical aperture 0.025 is the one at the image: with it the printed Airy radius of 14.71 µm
  follows (0.61 × wavelength / NA).
- With the printed image distance of 0.355 the image is out of focus on the axis: paraxial rays meet
  0.435 behind the last surface. The best focus at the printed aperture is 0.434 behind it, with a
  path difference of 0.00 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

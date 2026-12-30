# Microscope built into a smartphone, 2x, embodiment 2

- lens: US12265209B2/embodiment-2
- source: US12265209B2
- example: Second embodiment, Tables 2A and 2B, in text.md
- type: microscope system
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -2.0
- numerical_aperture: 0.046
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

- Object at a distance of 0.29 from surface 1.
- Stop: surface 10.
- Aperture: numerical aperture 0.046.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.52 / 64.2 | cover plate |
| 2 | infinity | 0.45 | air |  |
| 3 | -0.70423 | 0.31 | 1.51 / 56.4 | first lens of the microscope part, asphere |
| 4 | -0.80645 | 0.04 | air | asphere |
| 5 | 0.52083 | 0.365 | 1.51 / 56.4 | asphere |
| 6 | 0.47393 | 0.265 | air | asphere |
| 7 | -25.84 | 0.2 | 1.85 / 23.8 |  |
| 8 | 1.4388 | 0.67 | 1.74 / 49.2 |  |
| 9 | -1.4388 | 0.1 | air |  |
| 10 | infinity | 0.1 | air | aperture stop |
| 11 | 3.003 | 0.949 | 1.54 / 56.1 | asphere |
| 12 | -4.1152 | 0.499 | air | asphere |
| 13 | -1.4599 | 0.581 | 1.64 / 23. | asphere |
| 14 | -3.3445 | 0.051 | air | asphere |
| 15 | 9.6154 | 1.17 | 1.54 / 56.1 | asphere |
| 16 | -4.1494 | 0.149 | air |  |
| 17 | 1.6367 | 0.616 | 1.53 / 56 | asphere |
| 18 | 1.1351 | 0.535 | air | asphere |
| 19 | infinity | 0.42 | 1.52 / 64.2 | filter plate |
| 20 | infinity | 0.89 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.98 | 1.91E-01 | 2.84E-03 | -1.97E-01 | 8.84E-02 | 3.44E-01 | -2.04E-01 | -2E-02 |
| 4 | -3.63 | 3.61E-01 | -4.26E-01 | 6.81E-02 | 3.11E-01 | 4.13E-02 | 1.59E-02 | -1.36E-01 |
| 5 | -2.22 | 2.69E-01 | 1.79E+00 | -1.3E+01 | 3.36E+01 | -9.58E+01 | 1.76E+02 | -1.14E+02 |
| 6 | -4.25 | 1.87E+00 | -4.34E+00 | -1.02E+01 | 1.61E+01 | 5.05E+01 | -8.27E+01 | 2.98E+02 |
| 11 | -2.2 | -1.79E-02 | -2.26E-02 | 8.46E-04 | -1.28E-02 | 1.44E-03 | -1.3E-03 | 0 |
| 12 | 7.23 | -5.81E-02 | -7.77E-03 | -7.7E-05 | 6.18E-03 | -2.86E-03 | -5.27E-04 | 0 |
| 13 | -0.819 | -9.62E-03 | 6.24E-02 | 1.41E-03 | -5.2E-03 | -1.21E-03 | 7.09E-04 | 1.26E-05 |
| 14 | 1.73 | -9.56E-05 | 4.88E-02 | -5.22E-03 | -1.93E-03 | 5.11E-04 | 9.68E-05 | -3.72E-05 |
| 15 | -37.9 | 8.28E-03 | -8.62E-03 | 2.48E-03 | -1.39E-04 | -8.9E-05 | -9.82E-06 | 7.83E-06 |
| 17 | -4.64 | -8.55E-02 | -3.92E-03 | 6.03E-03 | -1.03E-03 | -2.53E-05 | 1.56E-05 | -1.32E-06 |
| 18 | -2.61 | -8.11E-02 | 1.94E-02 | -2.89E-03 | 1.7E-04 | 5.02E-06 | -8.37E-07 | -9.9E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4909 | mm | 0.0182 | printed | text |
| magnification | lateral magnification |  | -2 |  | 0.193 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 1.4909, calculated 1.5083: the indices are printed with two
  decimals only; `magnification` is printed as a round number, 2×, calculated -2.184.
- The column "Radius of curvature" of this table holds the curvature, 1 / radius, in 1/mm. The radii
  here are calculated from it. With the numbers taken as radii the light does not get through the
  lens; as curvatures they give the printed focal length.
- The numerical aperture 0.046 is the one at the image: with it the printed Airy radius of 7.828 µm
  follows (0.61 × wavelength / NA).
- With the printed image distance of 0.89 the image is out of focus on the axis: paraxial rays meet
  1.095 behind the last surface. The best focus at the printed aperture is 1.073 behind it, with a
  path difference of 0.01 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

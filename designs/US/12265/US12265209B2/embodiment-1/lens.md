# Microscope built into a smartphone, 2x, embodiment 1

- lens: US12265209B2/embodiment-1
- source: US12265209B2
- example: First embodiment, Tables 1A and 1B, in text.md
- type: microscope system
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -2.0
- numerical_aperture: 0.035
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

- Object at a distance of 1.35 from surface 1.
- Stop: surface 9.
- Aperture: numerical aperture 0.035.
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
| 10 | 3.37 | 0.806 | 1.54 / 56.1 | asphere |
| 11 | 332 | 0.154 | air | asphere |
| 12 | 15.4 | 0.46 | 1.64 / 23.3 | asphere |
| 13 | 5.43 | 0.818 | air | asphere |
| 14 | -15.8 | 1.16 | 1.54 / 56.1 | asphere |
| 15 | -3.91 | 0.508 | air | asphere |
| 16 | -1.82 | 0.988 | 1.64 / 23.3 | asphere |
| 17 | -2.88 | 0.104 | air | asphere |
| 18 | 3.33 | 1.68 | 1.54 / 56.1 | asphere |
| 19 | 2.96 | 1 | air | asphere |
| 20 | infinity | 0.6 | 1.517 / 64.2 | filter plate |
| 21 | infinity | 2.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | -4.12E-02 | 2.63E-03 | 4.19E-04 | 1.2E-04 | -4.67E-05 | 3.66E-06 | 0 |
| 4 | -11.8 | -1.67E-02 | 6.93E-04 | 7.12E-04 | -4.52E-05 | -1.63E-05 | 2E-06 | 0 |
| 5 | -2.89 | 9.75E-03 | -2.08E-02 | 4.82E-03 | -1.19E-04 | -5.03E-04 | 6.8E-05 | 0 |
| 6 | -1.8 | 1.88E-02 | -5.61E-02 | -2.05E-03 | 6.31E-03 | -1.14E-03 | 4.56E-05 | 0 |
| 7 | -0.474 | 1.88E-02 | 3.54E-02 | -1.29E-02 | -2.61E-02 | 2.57E-02 | 1.48E-02 | -1.41E-02 |
| 8 | -1 | 8.3E-02 | 1.38E-01 | -1.38E-01 | 6.39E-02 | 5.54E-01 | -6.03E-01 | 0 |
| 10 | -0.337 | 7.68E-04 | 2.83E-04 | -1.68E-04 | 4.43E-05 | -1.37E-05 | 8.1E-07 | -2.01E-07 |
| 11 | 0 | -6.63E-04 | -1.27E-03 | 1.67E-04 | -9.46E-05 | 2.2E-06 | -3.16E-07 | 2.71E-07 |
| 12 | 0 | -2.18E-03 | -5.54E-04 | 1.74E-04 | -7.16E-05 | -1.57E-05 | 8.72E-06 | -5.63E-07 |
| 13 | -1.95 | 1.79E-03 | 3.16E-04 | 4.69E-04 | -2.21E-04 | 3.97E-05 | 2.14E-06 | -5.33E-07 |
| 14 | 12.8 | -9.29E-03 | -2.15E-04 | 4.59E-04 | -2.04E-04 | 2.45E-05 | -1.14E-06 | 4.85E-07 |
| 15 | -29.4 | -4.53E-02 | 1.28E-02 | -2.31E-03 | 2.94E-04 | -2.31E-05 | -1.11E-06 | 3.29E-07 |
| 16 | -6.57 | -4.03E-02 | 9.43E-03 | -1.35E-04 | -1.28E-04 | -7.65E-06 | 4.27E-06 | -3.01E-07 |
| 17 | -3.74 | -1.87E-02 | 3.18E-03 | -1.09E-04 | 4.63E-06 | -1.4E-06 | 9.23E-08 | -1.67E-09 |
| 18 | -14.1 | -1.83E-02 | 1.37E-03 | -2.83E-05 | -8.56E-07 | 5.03E-08 | -7.78E-10 | 3.53E-12 |
| 19 | -5.52 | -9.78E-03 | 7.43E-04 | -4.3E-05 | 1.31E-06 | -6.41E-09 | -8.42E-10 | 1.78E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.35 | mm | 0.0325 | printed | text |
| magnification | lateral magnification |  | -2 |  | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 3.35, calculated 3.3809: the indices are printed with two
  decimals only.
- The table of aspheres of this embodiment is printed one line too low: its line "4" is taken for
  surface 3 and so on. The same first lens stands in US12638664B2 with the right numbers, and only
  so does the light on the axis come together.
- Sign corrected: A12 of surface 10 (1.37e-05 printed, -1.37e-05 taken). The same lens surfaces
  stand, some of them scaled or turned round, in other embodiments of this patent and of
  US12638664B2 with the other sign.
- The numerical aperture 0.035 is the one at the image: with it the printed Airy radius of 10.31 µm
  follows (0.61 × wavelength / NA).
- With the printed image distance of 2.1 the image is out of focus on the axis: paraxial rays meet
  2.322 behind the last surface. The best focus at the printed aperture is 2.340 behind it, with a
  path difference of 0.00 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

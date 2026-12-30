# Microscope built into a smartphone, 1x, embodiment 3

- lens: US12265209B2/embodiment-3
- source: US12265209B2
- example: Third embodiment, Tables 3A and 3B, in text.md
- type: microscope system
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.35
- numerical_aperture: 0.046
- wavelength_um: 0.5876
- reading: AI

## Description

A complete small microscope for a smartphone, for Scopgenx Private Limited, from the patent
"Smartphone and/or other devices with high resolution microscopic features". The specimen lies just
outside the cover plate. A first group of plastic lenses in front of the stop and the lenses of a
phone camera behind it make a picture on the sensor, 1 times as large by the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.58 from surface 1.
- Stop: surface 10.
- Aperture: numerical aperture 0.046.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.5168 / 64.2 | cover plate |
| 2 | infinity | 0.9 | air |  |
| 3 | -1.41 | 0.62 | 1.50914 / 56.4 | first lens of the microscope part, asphere |
| 4 | -1.61 | 0.08 | air | asphere |
| 5 | 1.04 | 0.73 | 1.50914 / 56.4 | asphere |
| 6 | 0.949 | 0.53 | air | asphere |
| 7 | -51.7 | 0.4 | 1.84666 / 23.8 |  |
| 8 | 2.88 | 1.34 | 1.743 / 49.2 |  |
| 9 | -2.88 | 0.4 | air |  |
| 10 | infinity | 0.4 | air | aperture stop |
| 11 | 1.87 | 0.99 | 1.5447 / 56.2 | asphere |
| 12 | -12.9 | 0.1 | air | asphere |
| 13 | -77.8 | 0.3 | 1.632 / 23.4 | asphere |
| 14 | 3.13 | 0.52 | air | asphere |
| 15 | -7.8 | 0.49 | 1.632 / 23.4 | asphere |
| 16 | -5.36 | 0.45 | air | asphere |
| 17 | -3.73 | 0.89 | 1.5447 / 56.2 | asphere |
| 18 | -1.73 | 0.67 | air | asphere |
| 19 | -3.74 | 0.5 | 1.5447 / 56.2 | asphere |
| 20 | 3.35 | 0.6 | air | asphere |
| 21 | infinity | 0.15 | 1.5163 / 64.1 | filter plate |
| 22 | infinity | 0.352 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.98 | 2.39E-02 | 8.89E-05 | -1.54E-03 | 1.73E-04 | 1.68E-04 | -2.49E-05 | -6.09E-07 |
| 4 | -3.63 | 4.51E-02 | -1.33E-02 | 5.32E-04 | 6.08E-04 | 2.02E-05 | 1.94E-06 | -4.16E-06 |
| 5 | -2.22 | 3.36E-02 | 5.6E-02 | -1.01E-01 | 6.56E-02 | -4.68E-02 | 2.14E-02 | -3.48E-03 |
| 6 | -4.25 | 2.34E-01 | -1.36E-01 | -7.96E-02 | 3.15E-02 | 2.47E-02 | -1.01E-02 | 9.1E-03 |
| 11 | 0.0861 | -3.69E-03 | -1.14E-03 | -2.92E-03 | 6.64E-04 | 3.53E-04 | -7.12E-04 | 0 |
| 12 | -30 | 4.47E-03 | 5.94E-03 | -2.09E-03 | -8.74E-03 | -4.98E-03 | 6.91E-03 | 0 |
| 13 | -30 | 8.27E-03 | 4.19E-02 | -2.66E-02 | -6.9E-03 | 9.56E-03 | 7.35E-05 | 0 |
| 14 | -2.3 | 2.27E-02 | 5.44E-02 | -3.29E-02 | 2.42E-02 | -1.22E-03 | 2.94E-04 | 0 |
| 15 | 8.25 | -4.32E-02 | -4.03E-03 | 1.57E-02 | -3.75E-03 | -8.88E-03 | 7.63E-03 | 0 |
| 16 | 2.99 | -2.26E-02 | 3.04E-03 | 2.19E-03 | -2.68E-04 | -1.46E-04 | 1.06E-04 | 0 |
| 17 | 0.307 | -8.54E-03 | 2.67E-03 | -6.87E-04 | 4.38E-05 | 8.97E-05 | 2.9E-07 | 0 |
| 18 | -3.57 | -3.59E-02 | 1.03E-02 | -2.05E-03 | 3.62E-04 | -3.27E-06 | -7.47E-07 | 0 |
| 19 | -2.03 | -3.54E-02 | 9.4E-03 | -4.07E-04 | -1.45E-04 | 2.68E-05 | -1.43E-06 | 0 |
| 20 | -21.4 | -2.92E-02 | 4.93E-03 | -6.84E-04 | 6.24E-05 | -4.4E-06 | 1.88E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.05 | mm | 0.0092 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** `f` is printed 2.05, calculated 2.0588: the indices are printed with two
  decimals only.
- The numerical aperture 0.046 is the one at the image: with it the printed Airy radius of 7.803 µm
  follows (0.61 × wavelength / NA).
- The patent gives a magnification of 1×. The table gives -1.35, so the printed one is not used as
  an expected value.
- With the printed image distance of 0.352 the image is out of focus on the axis: paraxial rays meet
  0.374 behind the last surface. The best focus at the printed aperture is 0.364 behind it, with a
  path difference of 0.00 waves. Focus there. Radii with three digits and indices with two leave no
  more.
- The half field is printed for the lens as a whole; the text does not say from where it is
  measured.
- The table was read by an AI from the text of the patent and traced before it was taken.

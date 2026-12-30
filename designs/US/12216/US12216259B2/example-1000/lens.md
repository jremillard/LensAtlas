# Folded telephoto lens for phones, 14.1 mm F/2.45, example 1000

- lens: US12216259B2/example-1000
- source: US12216259B2
- example: Example 1000, tables 8 and 9 in text.md
- type: phone camera, telephoto
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.1
- f_number: 2.45
- half_field_deg: 15.7
- wavelength_um: 0.555
- reading: AI

## Description

A telephoto lens for a phone by Corephotonics, from the patent "Large-aperture compact scanning tele
cameras". A prism in front of the lens turns the light by 90 degrees into the flat phone and tilts
to look around in the scene, so a small field can be moved over the picture of a wide camera.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.121 | air | aperture stop |
| 2 | 4.321 | 2.708 | 1.48 / 84.1 | asphere |
| 3 | 208.561 | 0.539 | air | asphere |
| 4 | 23.819 | 0.709 | 1.57 / 37.4 | asphere |
| 5 | -11.728 | 0.062 | air | asphere |
| 6 | -8.405 | 0.308 | 1.61 / 25.6 | asphere |
| 7 | 7.678 | 0.811 | air | asphere |
| 8 | -58.073 | 1.934 | 1.67 / 19.2 | asphere |
| 9 | -5.062 | 0.038 | air | asphere |
| 10 | -35.454 | 1.794 | 1.61 / 25.6 | asphere |
| 11 | 9.54 | 1.157 | air | asphere |
| 12 | -67.401 | 0.525 | 1.67 / 19.2 | asphere |
| 13 | 12.096 | 3.371 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter |
| 15 | infinity | 0.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.3E-04 | -1.2E-05 | -1.85E-06 | 1.87E-07 | -5.47E-08 | 3.88E-09 | -2.08E-10 |
| 3 | 0 | 7.73E-04 | -2.67E-04 | -5.52E-06 | 2.38E-06 | -1.56E-07 | 8.6E-09 | -2.61E-10 |
| 4 | 0 | -7.46E-04 | -4.36E-04 | -1.63E-05 | 5.83E-06 | 2.11E-08 | -4.48E-08 | 1.98E-09 |
| 5 | 0 | -1.9E-03 | 2.66E-05 | -1.3E-06 | 1.6E-06 | -9.67E-07 | 9.65E-08 | -2.76E-09 |
| 6 | 0 | 1.67E-03 | -5.8E-04 | 8.83E-05 | -5.04E-06 | 5.46E-07 | -1.04E-07 | 4.93E-09 |
| 7 | 0 | 3.06E-03 | -2.99E-04 | -5.92E-05 | 3.02E-05 | -3.15E-06 | 3.96E-07 | -2.26E-08 |
| 8 | 0 | -1.9E-03 | 3.91E-04 | -1.26E-04 | 5.48E-06 | 1.13E-06 | -1.54E-07 | 5.51E-09 |
| 9 | 0 | -1.56E-03 | 2.81E-04 | -1.86E-05 | -6.04E-06 | 1.08E-06 | -7.98E-08 | 2.33E-09 |
| 10 | 0 | -3.81E-03 | -1.27E-04 | 1.13E-04 | -1.19E-05 | 2.81E-07 | 1.09E-07 | -6.13E-09 |
| 11 | 0 | -3.87E-03 | -7.18E-04 | 1.83E-04 | -3.44E-05 | 4.58E-06 | -4.02E-07 | 1.43E-08 |
| 12 | 0 | -2.57E-02 | 1.22E-03 | -4.89E-05 | -4.84E-06 | -2.96E-06 | 6.02E-07 | -2.54E-08 |
| 13 | 0 | -2.37E-02 | 2.34E-03 | -1.49E-04 | -1.79E-06 | 1.11E-06 | -5E-08 | 4.36E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.1 | mm | 0.28 | printed | table 8, with indices of two decimals |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only, so the focal length comes out as 14.15
  instead of 14.1 mm. The printed focal lengths of the single lenses give the full indices 1.4857,
  1.5699, 1.6185, 1.6769, 1.6185, 1.6770 at 555 nm; with them the focal length is 14.11 mm and the
  image lies 0.356 mm behind the filter, printed is 0.350. The table keeps the printed indices.
- Traced in space with these indices and nine tenths of the aperture, points on the axis and at 50
  and 80 % of the half field are blurred over 0.9, 1.0, 3.8 micrometers rms, so all aspheric terms
  are right.
- The prism in front of the lens is not in the table. The lenses are cut flat above and below; the
  aperture is not round, the printed F-number is that of a round aperture of the same area.
- The table was read by an AI from the text of the patent and traced before it was taken.

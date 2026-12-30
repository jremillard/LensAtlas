# Folded telephoto lens for phones, 14.1 mm F/2.45, example 900

- lens: US12216259B2/example-900
- source: US12216259B2
- example: Example 900, tables 6 and 7 in text.md
- type: phone camera, telephoto
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.1
- f_number: 2.45
- half_field_deg: 11.5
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
- Half field: 11.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.246 | air | aperture stop |
| 2 | 3.981 | 1.941 | 1.48 / 84.1 | asphere |
| 3 | -44.268 | 1.288 | air | asphere |
| 4 | 23.035 | 0.281 | 1.61 / 25.6 | asphere |
| 5 | 4.224 | 0.02 | air | asphere |
| 6 | 3.832 | 0.531 | 1.53 / 55.7 | asphere |
| 7 | 4.684 | 1.504 | air | asphere |
| 8 | 43.147 | 0.869 | 1.66 / 20.4 | asphere |
| 9 | -5.655 | 0.018 | air | asphere |
| 10 | -9.456 | 0.238 | 1.61 / 25.6 | asphere |
| 11 | 12.423 | 3.16 | air | asphere |
| 12 | -3.038 | 1.058 | 1.53 / 55.7 | asphere |
| 13 | -5.57 | 0.941 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter |
| 15 | infinity | 0.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.85E-04 | -1.13E-05 | -2.76E-06 | -9.98E-08 | -5.82E-10 | 7.38E-10 | -1.79E-10 |
| 3 | 0 | 8.43E-04 | -5.11E-05 | -4.46E-07 | 2.27E-07 | -8.02E-09 | -1.13E-09 | 6.18E-11 |
| 4 | 0 | -1.17E-03 | 1.34E-06 | -2.87E-06 | 1.51E-06 | 1.92E-07 | -6.49E-09 | -1.47E-09 |
| 5 | 0 | 2.58E-03 | 1.86E-05 | 6.27E-05 | 8.43E-06 | 2.83E-07 | 1.11E-07 | -2.77E-08 |
| 6 | 0 | 2.92E-03 | -3.5E-04 | 5.1E-05 | 7.31E-06 | 1.28E-06 | -1.04E-07 | -1.23E-08 |
| 7 | 0 | 9.39E-04 | -1.77E-04 | -2.83E-05 | 3.52E-06 | 8.01E-07 | 5.64E-07 | -6.36E-08 |
| 8 | 0 | 1.43E-03 | -6.1E-04 | -1.44E-04 | -1.32E-05 | -2.77E-06 | -5.16E-07 | 9.1E-08 |
| 9 | 0 | -3.91E-03 | -4.05E-04 | 1.55E-05 | -1.41E-06 | -1.75E-06 | -4.88E-07 | 5.63E-08 |
| 10 | 0 | -2.93E-03 | -5.1E-04 | 2.28E-04 | 3.56E-05 | 9.7E-07 | -9.49E-07 | 4.3E-08 |
| 11 | 0 | 5.67E-03 | -4.18E-04 | 9.28E-05 | 1.35E-05 | -9.57E-07 | 9.48E-07 | -1.14E-07 |
| 12 | 0 | -3.5E-03 | -7.08E-04 | 5.45E-04 | -2E-04 | -1.59E-05 | 7.95E-06 | -4.71E-07 |
| 13 | 0 | -1.21E-02 | 9.04E-04 | -9.24E-05 | -7.71E-06 | -5.1E-06 | 9.72E-07 | -3.87E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.1 | mm | 0.28 | printed | table 6, with indices of two decimals |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only, so the focal length comes out as 14.36
  instead of 14.1 mm. The printed focal lengths of the single lenses give the full indices 1.4858,
  1.6186, 1.5362, 1.6666, 1.6186, 1.5362 at 555 nm; with them the focal length is 14.10 mm and the
  image lies 0.347 mm behind the filter, printed is 0.350. The table keeps the printed indices.
- Traced in space with these indices and nine tenths of the aperture, points on the axis and at 50
  and 80 % of the half field are blurred over 0.5, 1.0, 1.6 micrometers rms, so all aspheric terms
  are right.
- The prism in front of the lens is not in the table. The lenses are cut flat above and below; the
  aperture is not round, the printed F-number is that of a round aperture of the same area.
- The table was read by an AI from the text of the patent and traced before it was taken.

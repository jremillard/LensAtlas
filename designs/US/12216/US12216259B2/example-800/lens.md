# Folded telephoto lens for phones, 17.37 mm F/2.35, example 800

- lens: US12216259B2/example-800
- source: US12216259B2
- example: Example 800, tables 4 and 5 in text.md
- type: phone camera, telephoto
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.37
- f_number: 2.35
- half_field_deg: 12.8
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
- Half field: 12.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.543 | air | aperture stop |
| 2 | 5.876 | 3.001 | 1.48 / 84.1 | asphere |
| 3 | -30.47 | 0.373 | air | asphere |
| 4 | -34.332 | 2.433 | 1.61 / 25.6 | asphere |
| 5 | 11.925 | 0.892 | air | asphere |
| 6 | -30.326 | 2.043 | 1.67 / 19.2 | asphere |
| 7 | -7.77 | 0.035 | air | asphere |
| 8 | -22.896 | 1.591 | 1.54 / 55.9 | asphere |
| 9 | -8.758 | 0.224 | air | asphere |
| 10 | -69.824 | 1.017 | 1.61 / 25.6 | asphere |
| 11 | 2962.171 | 0.927 | air | asphere |
| 12 | -4.642 | 0.347 | 1.61 / 25.6 | asphere |
| 13 | -38.037 | 5.279 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter |
| 15 | infinity | 0.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.45E-06 | 1.03E-05 | -9.26E-07 | 8.22E-08 | -2.68E-09 | 5.28E-13 | -2.97E-14 |
| 3 | 0 | -7.38E-05 | 1.77E-06 | -1.09E-06 | 1.02E-07 | -1.97E-09 | -7.4E-14 | 9.91E-15 |
| 4 | 0 | -1.19E-03 | -1.87E-05 | 1.97E-06 | 1.94E-07 | -7.91E-09 | 3.55E-12 | 4.1E-13 |
| 5 | 0 | -2.78E-04 | -2.26E-04 | -8.07E-06 | 2.41E-06 | -8.91E-08 | 1.09E-09 | 8.66E-13 |
| 6 | 0 | 1.31E-03 | -5.27E-04 | 7.78E-06 | -2.89E-06 | 5.28E-07 | -1.95E-08 | -4.33E-13 |
| 7 | 0 | 5.97E-04 | -2.77E-04 | -1.68E-05 | 5.15E-06 | -2.86E-07 | 7.01E-09 | 6.35E-12 |
| 8 | 0 | -2.2E-03 | 1.74E-04 | -3.81E-05 | 1.19E-06 | 1.26E-07 | -6.82E-09 | -5.07E-12 |
| 9 | 0 | -1.95E-03 | -1.73E-04 | -6.31E-06 | 3.1E-07 | 2.95E-07 | -3.4E-08 | 1.09E-09 |
| 10 | 0 | 1.16E-04 | -8.54E-04 | 3.38E-05 | 8.06E-06 | -1.52E-07 | -2.21E-08 | 1.29E-10 |
| 11 | 0 | 4.28E-04 | -7.22E-04 | 4.63E-05 | 3.53E-06 | 2.9E-08 | -2.34E-08 | 6.33E-10 |
| 12 | 0 | -3.11E-03 | -1.03E-04 | -6.08E-06 | 3.71E-07 | 2.55E-08 | -6.72E-08 | 5.93E-09 |
| 13 | 0 | -3.09E-03 | 1.09E-04 | 8.66E-06 | -2.01E-06 | -1.59E-07 | 3.54E-08 | -1.12E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.37 | mm | 0.35 | printed | table 4, with indices of two decimals |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only, so the focal length comes out as 17.60
  instead of 17.37 mm. The printed focal lengths of the single lenses give the full indices 1.4857,
  1.6185, 1.6770, 1.5461, 1.6185, 1.6186 at 555 nm; with them the focal length is 17.36 mm and the
  image lies 0.346 mm behind the filter, printed is 0.350. The table keeps the printed indices.
- Traced in space with these indices and nine tenths of the aperture, points on the axis and at 50
  and 80 % of the half field are blurred over 2.7, 3.0, 2.7 micrometers rms, so all aspheric terms
  are right.
- The prism in front of the lens is not in the table. The lenses are cut flat above and below; the
  aperture is not round, the printed F-number is that of a round aperture of the same area.
- The table was read by an AI from the text of the patent and traced before it was taken.

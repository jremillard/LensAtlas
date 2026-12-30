# Folded telephoto lens for phones, 14.1 mm F/2.43, example 1100

- lens: US12216259B2/example-1100
- source: US12216259B2
- example: Example 1100, tables 10 and 11 in text.md
- type: phone camera, telephoto
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.1
- f_number: 2.43
- half_field_deg: 13.7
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
- Half field: 13.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.058 | air | aperture stop |
| 2 | 4.43 | 1.6 | 1.48 / 84.1 | asphere |
| 3 | 85.664 | 1.088 | air | asphere |
| 4 | 8.627 | 0.819 | 1.53 / 55.69 | asphere |
| 5 | -24.809 | 0.109 | air | asphere |
| 6 | -8.65 | 0.503 | 1.61 / 25.59 | asphere |
| 7 | 4.256 | 0.517 | air | asphere |
| 8 | 7.547 | 1.6 | 1.67 / 19.24 | asphere |
| 9 | -22.121 | 0.037 | air | asphere |
| 10 | 5.421 | 0.788 | 1.61 / 25.59 | asphere |
| 11 | 3.276 | 2.994 | air | asphere |
| 12 | -17.791 | 0.683 | 1.53 / 55.69 | asphere |
| 13 | -30.272 | 2.382 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.17 | filter |
| 15 | infinity | 0.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.19E-04 | -1.78E-05 | -4.48E-06 | -8.07E-08 | -1.64E-08 | -8.77E-10 | -1.34E-10 |
| 3 | 0 | -1.12E-03 | 2.33E-04 | -4.2E-05 | 4.57E-06 | -4.19E-07 | 2.34E-08 | -6.24E-10 |
| 4 | 0 | -6.44E-03 | 6.51E-04 | -4.4E-05 | 2.04E-06 | 8.43E-08 | 7.98E-09 | -1.44E-09 |
| 5 | 0 | -2.21E-04 | -4.15E-04 | 3.01E-05 | 1.9E-05 | -3.57E-06 | 1.45E-07 | 4.15E-09 |
| 6 | 0 | 7.41E-03 | -1.55E-03 | 2.67E-04 | -2.54E-05 | 2.21E-06 | -2.67E-07 | 1.7E-08 |
| 7 | 0 | -5.36E-03 | 1.97E-04 | -3.28E-05 | -1.36E-06 | 1.91E-06 | -4.06E-07 | 4.19E-08 |
| 8 | 0 | 1.57E-03 | -1.49E-03 | 2.62E-04 | -8.49E-05 | 1.59E-05 | -2.24E-06 | 1.37E-07 |
| 9 | 0 | -8.09E-03 | 5.64E-04 | -3.26E-04 | 7.59E-05 | -9.18E-06 | 5.63E-07 | -1.18E-08 |
| 10 | 0 | -3.63E-02 | 2.08E-03 | 2.51E-04 | -2.96E-05 | 2.33E-06 | -2.2E-07 | 8.14E-09 |
| 11 | 0 | -2.75E-02 | 1.6E-03 | 9.49E-04 | -3.33E-04 | 5.92E-05 | -5.44E-06 | 2.06E-07 |
| 12 | 0 | -1.02E-02 | 2.26E-04 | -1.51E-04 | 5E-05 | -8.69E-06 | 8.68E-07 | -3.28E-08 |
| 13 | 0 | -9.62E-03 | -1.91E-05 | 1.57E-05 | -3.19E-06 | 4.16E-07 | -3.72E-08 | 2.12E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.1 | mm | 0.28 | printed | table 10, with indices of two decimals |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only, so the focal length comes out as 14.28
  instead of 14.1 mm. The printed focal lengths of the single lenses give the full indices 1.4857,
  1.5365, 1.6185, 1.6770, 1.6183, 1.5365 at 555 nm; with them the focal length is 14.10 mm and the
  image lies 0.351 mm behind the filter, printed is 0.350. The table keeps the printed indices.
- Traced in space with these indices and nine tenths of the aperture, points on the axis and at 50
  and 80 % of the half field are blurred over 2.8, 2.9, 3.7 micrometers rms, so all aspheric terms
  are right.
- The prism in front of the lens is not in the table. The lenses are cut flat above and below; the
  aperture is not round, the printed F-number is that of a round aperture of the same area.
- The sister patents US12326545B2, US12411321B1 and US12831101B2 print other signs for some aspheric
  terms of this example (A8 and A16 of surface 2, A8 of surface 4, A6 of surface 5). With the signs
  of this patent the picture is sharp, with theirs the blur is a hundred times larger.
- The table was read by an AI from the text of the patent and traced before it was taken.

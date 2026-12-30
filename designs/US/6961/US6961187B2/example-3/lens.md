# Zoom lens with a deformable mirror, 6 to 12 mm

- lens: US6961187B2/example-3
- source: US6961187B2
- example: Numerical data 3, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for small cameras by Olympus. A thin mirror in the front group folds the light by 90
degrees, and electrodes bend it. Its changing shape keeps the picture sharp while only one group
moves for the zoom. The mirror stands behind a small prism.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way. The material after a mirror is the one before it.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K = 0 is a sphere.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j.
  In the patent they are called C4 (x²), C6 (y²), C8 (x²y), C10 (y³), C11 (x⁴), C13 (x²y²), C15
  (y⁴).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y. Its
  thickness follows the new z axis.
- The patent gives the place of each surface (Y, Z) and its turn α from a reference plane. So each
  surface has a coordinate break to its place and one back. α has the opposite sign here; only so
  the light passes the middle of the stop and of the image.
- The terms C4, C6, C8, C10, C11, C13, C15 of the deformable mirror change with the position. They
  are columns of the table in the System section.

## System

- Object at infinity.
- Stop: surface 22.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 37, plane.

| position | d21 | d25 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | F-number | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.09 | 0.54 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.8 | 23.83 | 18.435 |
| 2 | 4.94 | 1.69 | -3.1791E-04 | -1.1944E-03 | -1.5277E-05 | 3.3405E-05 | 6.2822E-06 | 4.5325E-05 | 4.3404E-05 | not given | not given | not given |
| 3 | 0.57 | 6.06 | -9.6676E-04 | -1.5055E-03 | -1.9864E-05 | 1.6222E-05 | 1.3029E-04 | 2.7205E-04 | 9.9496E-05 | 3.8 | 12.455 | 9.46 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 15.38 | 3.8 | 1.7368 / 52.0 |  |
| 2 | sphere | 7.14 | 3.42 | air |  |
| 3 | XY polynomial | infinity | 12.8 | 1.5254 / 56.2 | prism, entrance face, also the reference for the tilts |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 0 | mirror | prism, plane face, total reflection |
| 6 | coordinate break |  | -1.2 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | air | prism, curved face, exit to the mirror |
| 9 | coordinate break |  | -0.24 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 12 | coordinate break |  | 0.24 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 0 | 1.5254 / 56.2 | prism, curved face, entrance from the mirror |
| 15 | coordinate break |  | 1.2 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0.5 | air | prism, plane face, exit |
| 18 | sphere | 6.33 | 1 | 1.6567 / 57.2 |  |
| 19 | even asphere | 3.91 | 1.22 | air |  |
| 20 | sphere | 9.8 | 1.23 | 1.8466 / 23.8 |  |
| 21 | sphere | 16.88 | d21 | air |  |
| 22 | sphere | infinity | 0.5 | air | stop |
| 23 | sphere | 6.3 | 3.8 | 1.7748 / 32.0 |  |
| 24 | sphere | -2.65 | 3.8 | 1.8466 / 23.8 |  |
| 25 | sphere | 26.15 | d25 | air |  |
| 26 | even asphere | 161.2 | 1.03 | 1.4907 / 67.5 |  |
| 27 | sphere | 5.26 | 3.3 | air |  |
| 28 | sphere | 7.19 | 3.64 | 1.7612 / 49.9 |  |
| 29 | sphere | -30.76 | 1 | 1.8459 / 23.8 |  |
| 30 | sphere | 16.83 | 0.56 | air |  |
| 31 | sphere | 18.17 | 2.19 | 1.6821 / 56.1 |  |
| 32 | even asphere | -5.27 | 0.5 | air |  |
| 33 | sphere | infinity | 1.44 | 1.5477 / 62.8 | filter |
| 34 | sphere | infinity | 0.8 | air |  |
| 35 | sphere | infinity | 0.6 | 1.5163 / 64.1 | cover glass |
| 36 | sphere | infinity | 1.39 | air |  |
| 37 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | -1.2268E-03 | -2.1917E-04 | 1.6701E-05 | -1.1442E-06 |
| 26 | 0 | 1.0967E-03 | 1.8687E-05 | 6.3331E-06 | -3.1901E-07 |
| 32 | 0 | 5.7769E-03 | -1.9362E-04 | 8.0712E-06 | -4.6917E-08 |

| term | surface 3 | surface 8 | surface 11 | surface 14 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 7.7408E-03 | -3.8674E-04 | C4 | -3.8674E-04 |
| x^0 y^2 | 1.2130E-02 | -4.3299E-04 | C6 | -4.3299E-04 |
| x^2 y^1 | -9.5088E-05 | 5.3805E-05 | C8 | 5.3805E-05 |
| x^0 y^3 | 4.9058E-05 | 0 | C10 | 0 |
| x^4 y^0 | 6.6613E-05 | 0 | C11 | 0 |
| x^2 y^2 | -1.5596E-06 | 0 | C13 | 0 |
| x^0 y^4 | 4.3465E-05 | 0 | C15 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 2.5 | 60 | 0 | 0 | decenter first |
| 6 | 0 | -2.5 | -60 | 0 | 0 | tilts first |
| 7 | 0 | 4.57 | 90 | 0 | 0 | decenter first |
| 9 | 0 | -4.57 | -90 | 0 | 0 | tilts first |
| 10 | 0 | 4.76 | 90 | 0 | 0 | decenter first |
| 12 | 0 | -4.76 | -90 | 0 | 0 | tilts first |
| 13 | 0 | 4.57 | 90 | 0 | 0 | decenter first |
| 15 | 0 | -4.57 | -90 | 0 | 0 | tilts first |
| 16 | 0 | 2.5 | 60 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_middle_1 | height y of the middle ray on the image | position 1, field (0, 0) | 0 | mm | 0.02 | printed | Numerical data 3, places of the prism faces |

## Printed but not compared

- The values of the conditions (powers of the mirror, η, D).
- The curves of the aberrations in the drawings.

## Notes

- The text says 6.0 to 12.0 mm for the focal length. The tables give less: about 5.2 to 8.1 mm (mean
  of x and y) in the middle of the picture. The magnifications of the moving group that the patent
  prints (η) fit the tables better, so the text is taken as a rounded aim.
- Surface 24: with the radius -2.65 the outer rays almost graze this cemented face. With 80 % of the
  aperture the light meets within 0.02 to 0.04 mm, with the full aperture within 0.02 to 0.4 mm. A
  misprint near there is possible but was not found.
- The patent numbers the last surface before the image 22 instead of 27.
- Position 2: the patent gives no F-number and no field.
- Aperture: the F-number belongs to the focal length in the text, so the entrance pupil diameter is
  2.14 mm at position 1 and 3.16 mm at position 3.
- Field: the patent prints the full angles. The table has half of them, in x and in y. The vertical
  angle at position 3 is printed as 28.07, which does not fit the picture of 5.3 x 4.0 mm; 18.92
  does (12 mm focal length).
- Check: a separate trace of this file with the full aperture. The light of a point meets within
  0.024, 0.112 and 0.135 mm in the middle of the picture at positions 1 to 3, and within 0.107 and
  0.257 mm or better at the edges at positions 1 and 3, root mean square.

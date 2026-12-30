# Compact plastic camera lens, f = 8.709 mm, F/4

- lens: US6414802B1/table-5
- source: US6414802B1
- example: Table 5
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 4.01
- half_field_deg: 26.37
- wavelength_um: 0.5461
- reading: AI

## Description

A short lens for a digital camera, with four small lenses. The first ones are weak and negative, the
middle one collects the light and the last strong negative one shortens the lens. Nearly all
surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for the first wavelength, 546.1 nm. The number V is formed with the two other
  wavelengths, 480 and 643.8 nm, so it is not the usual Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object: 1828 mm in front of surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.702181 | 0.993383 | 1.492067 / 57.47 | ACRYL, asphere |
| 2 | -3.057447 | 3.503 | air | asphere |
| 3 | infinity | 1.526 | air | aperture stop |
| 4 | 5.478221 | 2.593481 | 1.492067 / 57.47 | ACRYL, asphere |
| 5 | -5.441035 | 1.255 | air | asphere |
| 6 | -2.181334 | 1 | 1.590088 / 30.09 | CARBO, asphere |
| 7 | 21.138383 | 0.8 | air | asphere |
| 8 | 7.220047 | 2.505124 | 1.492067 / 57.47 | ACRYL, asphere |
| 9 | -3.781015 | 1.28 | air | asphere |
| 10 | infinity | 0.5 | 1.518721 / 63.98 | GLASS16 |
| 11 | infinity | 0 | air |  |
| 12 | infinity | 1.4 | 1.550000 / 55.00 | GLASS18 |
| 13 | infinity | 0 | air |  |
| 14 | infinity | 1 | 1.518721 / 63.98 | BK7 |
| 15 | infinity | 3.096984 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.0789E-02 | 4.37E-04 | 3.4575E-05 | 8.5312E-06 |
| 2 | 0 | 8.419E-03 | 8.2533E-05 | 8.7405E-05 | -6.4345E-06 |
| 4 | 0 | 2.926E-03 | 4.86E-04 | 5.2554E-06 | 1.9254E-06 |
| 5 | -0.5 | 3.504E-03 | 7.6571E-05 | 3.64E-04 | -4.536E-05 |
| 6 | 0 | 4.121E-03 | 2.268E-03 | 3.53E-04 | 2.1025E-05 |
| 7 | 0 | -9.885E-03 | 6.6E-04 | 7.187E-05 | -1.1261E-05 |
| 8 | 0 | -3.873E-03 | -7.1717E-05 | 4.572E-05 | -2.1033E-06 |
| 9 | 0 | 4.438E-03 | 1.42E-04 | -1.163E-05 | 2.0009E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.708503 | mm | 0.0348 | printed | below the lens table |
| bf | back focal length |  | 3.096984 | mm | 0.06 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index table leaves out BK7. The value of table 4 is used.
- The object is at 1828 mm. The printed focal length holds for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.

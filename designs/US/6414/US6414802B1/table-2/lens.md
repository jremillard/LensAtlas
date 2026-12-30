# Compact plastic camera lens, f = 10.02 mm, F/4

- lens: US6414802B1/table-2
- source: US6414802B1
- example: Table 2
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 4.007
- half_field_deg: 20.0
- wavelength_um: 0.5461
- reading: AI

## Description

A short lens for a digital camera, with three small lenses. The first ones are weak and negative,
the middle one collects the light and the last strong negative one shortens the lens. Nearly all
surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for the first wavelength, 546.1 nm. The number V is formed with the two other
  wavelengths, 480 and 643.8 nm, so it is not the usual Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.871869 | 0.882563 | 1.492067 / 57.47 | ACRYL, asphere |
| 2 | -2.078649 | 0.077102 | air | asphere |
| 3 | infinity | 1.362577 | air | aperture stop |
| 4 | 4.385774 | 2.038735 | 1.492067 / 57.47 | ACRYL, asphere |
| 5 | -4.896073 | 0.2185 | air | asphere |
| 6 | -2.583927 | 1.75298 | 1.590088 / 30.09 | CARBO, asphere |
| 7 | -7.200777 | 5 | air | asphere |
| 8 | infinity | 0.873 | 1.518721 / 63.98 | BK7 |
| 9 | infinity | 3.121103 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.2092E-02 | 4.971E-03 | -2.012E-03 | 7.59E-04 |
| 2 | 0 | 1.6915E-02 | 1.905E-03 | -5.66E-04 | 2.28E-04 |
| 4 | 0 | -5.42E-04 | -1.445E-03 | -1.7676E-05 | -2.1005E-05 |
| 5 | 0 | 5.32E-04 | -9.13E-04 | 9.7818E-05 | -2.6015E-05 |
| 6 | 0 | 2.975E-02 | -1.536E-03 | 3.57E-04 | -1.7813E-05 |
| 7 | 0 | 1.5015E-02 | -5.16E-04 | 1.57E-04 | -1.7916E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.018215 | mm | 0.0401 | printed | below the lens table |
| bf | back focal length |  | 3.121103 | mm | 0.0125 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

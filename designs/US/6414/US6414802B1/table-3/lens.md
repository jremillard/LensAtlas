# Compact plastic camera lens, f = 10 mm, F/4.2

- lens: US6414802B1/table-3
- source: US6414802B1
- example: Table 3
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 4.201
- half_field_deg: 25.0
- wavelength_um: 0.54
- reading: AI

## Description

A short lens for a digital camera, with four small lenses. The first ones are weak and negative, the
middle one collects the light and the last strong negative one shortens the lens. Nearly all
surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for the first wavelength, 540 nm. The number V is formed with the two other
  wavelengths, 450 and 620 nm, so it is not the usual Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.668669 | 2.400985 | 1.492403 / 46.94 | ACRYL, asphere |
| 2 | -5.645963 | 0.4329 | air |  |
| 3 | 3.787009 | 3.639209 | 1.492403 / 46.94 | ACRYL, aperture stop, asphere |
| 4 | -3.143441 | 0.721 | air |  |
| 5 | -2.452537 | 1.551295 | 1.595772 / 24.67 | STYRE, asphere |
| 6 | -42.455643 | 5 | air | asphere |
| 7 | 15.018072 | 2 | 1.519039 / 53.07 | BK7 |
| 8 | -12.712902 | 3.861206 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.918E-02 | -1.186E-03 | 1.94E-04 | 2.4289E-06 |
| 3 | 0 | -1.1463E-02 | -2.98E-04 | -5.0005E-05 | -3.0879E-05 |
| 5 | 0 | 2.7499E-02 | -1.863E-03 | 2.68E-04 | 2.1667E-05 |
| 6 | 0 | 1.6636E-02 | -1.448E-03 | 1.53E-04 | -1.0934E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.003465 | mm | 0.04 | printed | below the lens table |
| bf | back focal length |  | 3.861206 | mm | 0.0154 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

# Compact plastic camera lens, f = 10 mm, F/4.5

- lens: US6414802B1/table-1
- source: US6414802B1
- example: Table 1
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 4.5
- half_field_deg: 25.0
- wavelength_um: 0.54
- reading: AI

## Description

A short lens for a digital camera, with three small lenses. The first ones are weak and negative,
the middle one collects the light and the last strong negative one shortens the lens. Nearly all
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
| 1 | -3.064874 | 2.400264 | 1.492403 / 46.94 | ACRYL, asphere |
| 2 | -7.562037 | 0.248357 | air |  |
| 3 | 3.722346 | 2.31384 | 1.492403 / 46.94 | ACRYL, aperture stop, asphere |
| 4 | -3.051072 | 0.500484 | air |  |
| 5 | -2.329861 | 1.033262 | 1.595772 / 24.67 | STYRE, asphere |
| 6 | -7.191681 | 5 | air | asphere |
| 7 | infinity | 0.8744 | 1.519039 / 53.07 | BK7 |
| 8 | infinity | 4.315274 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.6073E-02 | -1.518E-03 | 2.91E-04 | -2.1617E-05 |
| 3 | 0 | -1.4628E-02 | -1.961E-03 | 1.8097E-05 | -5.8687E-05 |
| 5 | 0 | 4.6559E-02 | -9.71E-04 | -4.3232E-05 | 8.7316E-05 |
| 6 | 0 | 2.8145E-02 | -1.72E-04 | -2.83E-04 | 4.1117E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.000093 | mm | 0.04 | printed | below the lens table |
| bf | back focal length |  | 4.315274 | mm | 0.0173 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

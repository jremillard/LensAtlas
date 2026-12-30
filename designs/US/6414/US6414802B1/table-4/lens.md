# Compact plastic camera lens, f = 10 mm, F/4

- lens: US6414802B1/table-4
- source: US6414802B1
- example: Table 4
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 4.0
- half_field_deg: 25.0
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

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.981542 | 0.956852 | 1.492067 / 57.47 | ACRYL, asphere |
| 2 | -2.437039 | 0.094142 | air | asphere |
| 3 | infinity | 2.527223 | air | aperture stop |
| 4 | 4.55125 | 3.503587 | 1.492067 / 57.47 | ACRYL, asphere |
| 5 | -5.535989 | 0.667224 | air | asphere |
| 6 | -2.557747 | 0.517987 | 1.590088 / 30.09 | CARBO, asphere |
| 7 | -7722.9 | 1.338772 | air | asphere |
| 8 | 35.060881 | 2.90445 | 1.492067 / 57.47 | ACRYL, asphere |
| 9 | -4.739874 | 3.277058 | air | asphere |
| 10 | infinity | 1 | 1.518721 / 63.98 | BK7 |
| 11 | infinity | 3.287032 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.5922E-02 | 2.042E-03 | -2.32E-04 | 2.38E-04 |
| 2 | 0 | 1.5826E-02 | -1.56E-04 | 3.65E-04 | -5.1713E-05 |
| 4 | 0 | 1.478E-03 | -5E-04 | 5.3849E-05 | -1.3072E-06 |
| 5 | 0 | 3.161E-03 | 1.368E-03 | -3.25E-04 | 2.6057E-05 |
| 6 | -1 | 3.2196E-02 | -4.592E-03 | 3.23E-04 | -7.2973E-06 |
| 7 | 0 | 2.6643E-02 | -3.928E-03 | 3.16E-04 | -1.1361E-05 |
| 8 | 0 | -5.367E-05 | 2.88E-04 | -2.8108E-05 | 4.8652E-07 |
| 9 | 0 | 2.044E-03 | -1.03E-04 | 1.4479E-05 | -6.6382E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | below the lens table |
| bf | back focal length |  | 3.287032 | mm | 0.0131 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

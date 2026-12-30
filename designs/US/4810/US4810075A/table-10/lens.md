# Wide projection television lens with a cooled tube, F/0.91, table 10

- lens: US4810075A/table-10
- source: US4810075A
- example: Table 10, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 0.91
- half_field_deg: 35.0
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide and bright lens that throws the picture of a 4.5 inch cathode ray tube on a 45 inch
screen, by Hitachi. It has three plastic lenses, all aspheric, and a weak one of glass that keeps
the focus when the room gets warmer. Two layers of liquid and a glass plate cool the tube. The
picture surface of the tube is itself an asphere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not say for which wavelength the index in the material column is. It is about 545
  nm, green.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- CC of the patent is K, AD is A4, AE is A6, AF is A8 and AG is A10.

## System

- Object at a distance of 819 from surface 1.
- Stop: 19.729 behind surface 2, as printed in the patent.
- F-number 0.91 (focal length divided by entrance pupil diameter).
- Half field: 35 degrees.
- Image: surface 12, asphere with the radius -119.63 and the terms in the table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.303 | 15.443 | 1.4936 | asphere |
| 2 | 649.802 | 19.9291 | air | asphere |
| 3 | 87.166 | 9 | 1.51827 |  |
| 4 | 286.017 | 2.5 | air |  |
| 5 | 133.85 | 14.5 | 1.4936 | asphere |
| 6 | -109.235 | 31.61 | air | asphere |
| 7 | -57.512 | 1.97 | 1.4936 | asphere |
| 8 | infinity | 3 | 1.41 | cooling liquid |
| 9 | infinity | 5 | 1.5403 | glass plate |
| 10 | infinity | 5 | 1.41 | cooling liquid |
| 11 | infinity | 12.5 | 1.5403 | front glass of the tube |
| 12 | -119.63 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.701 | -1.481E-06 | -3.326E-10 | -7.6072E-13 | 2.4036E-16 |
| 2 | -100 | -1.484E-06 | -6.013E-10 | -7.1801E-14 | 8.011E-17 |
| 5 | -39.1825 | 1.4414E-06 | 1.9887E-10 | -1.7072E-13 | 2.7198E-16 |
| 6 | -5.7556 | -1.4915E-07 | 5.4784E-10 | -2.882E-13 | 2.0724E-16 |
| 7 | -0.2047 | -5.8814E-06 | -8.5215E-10 | -7.0166E-13 | -3.1001E-16 |
| 12 | -3.0554 | 8.4036E-07 | 8.036E-11 | -6.4008E-14 | 6.4367E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.1 |  | 0.0025 | printed | text: 10 times enlarging |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the screen. Magnification: the patent prints 10, from the tube to the screen. Here the
  light comes from the screen.
- Half field: half of "almost 70 degrees".
- The diaphragm lies close to the vertex of surface 3. The patent lists it as a row of its own.
- The patent numbers the surfaces S1, S2, S32, S42, S34, S44, S5 and so on. S34 and S44 are the
  strong plastic lens, S32 and S42 a weak glass lens.
- Light on the axis: up to 95 % of the aperture it meets within about 0.1 mm, only the outermost
  ring misses by up to 1.5 mm. A small rounding of the terms changes this.
- The table was read by an AI from the text of the patent and traced before it was taken.

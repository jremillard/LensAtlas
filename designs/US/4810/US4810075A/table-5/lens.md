# Wide projection television lens with a cooled tube, F/0.91, table 5

- lens: US4810075A/table-5
- source: US4810075A
- example: Table 5, in text.md
- type: projection lens
- elements: 4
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
screen, by Hitachi. It has three plastic lenses, all aspheric. Two layers of liquid and a glass
plate cool the tube. The picture surface of the tube is itself an asphere.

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
- Stop: 28.68 behind surface 2, as printed in the patent.
- F-number 0.91 (focal length divided by entrance pupil diameter).
- Half field: 35 degrees.
- Image: surface 10, asphere with the radius -119.63 and the terms in the table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.8929 | 14.764 | 1.4936 | asphere |
| 2 | 1344.7 | 25.089 | air | asphere |
| 3 | 73.128 | 22.5 | 1.4936 | asphere |
| 4 | -95.217 | 29.876 | air | asphere |
| 5 | -52.509 | 1.97 | 1.4936 | asphere |
| 6 | infinity | 3 | 1.41 | cooling liquid |
| 7 | infinity | 5 | 1.5403 | glass plate |
| 8 | infinity | 5 | 1.41 | cooling liquid |
| 9 | infinity | 12.5 | 1.5403 | front glass of the tube |
| 10 | -119.63 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.9294 | -1.0254E-06 | -3.8279E-10 | -6.1606E-13 | 1.3589E-16 |
| 2 | -16710.2 | -8.47E-07 | -7.2228E-10 | -2.0155E-14 | 1.674E-17 |
| 3 | 0.6876 | -8.2913E-07 | 2.1159E-09 | -1.8364E-12 | 7.3846E-16 |
| 4 | -7.887 | -3.8067E-07 | 1.2746E-10 | -5.84E-14 | 1.6748E-16 |
| 5 | -0.1521 | -4.8868E-06 | -2.875E-09 | 2.3051E-12 | -1.6748E-15 |
| 10 | -3.0554 | 8.4036E-07 | 8.036E-11 | -6.4008E-14 | 6.4367E-18 |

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
- The diaphragm lies inside the hollow of surface 3. The patent lists it as a row of its own.
- Asphere of S2: one power of ten lacks its minus in the text. It is taken as in the other examples.
- The patent numbers the surfaces S1, S2, S3, S4, S5 and so on.
- Light on the axis: up to 95 % of the aperture it meets within about 0.1 mm, only the outermost
  ring misses by up to 1.5 mm. A small rounding of the terms changes this.
- The table was read by an AI from the text of the patent and traced before it was taken.

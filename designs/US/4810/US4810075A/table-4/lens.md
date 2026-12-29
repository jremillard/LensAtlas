# Wide projection television lens with a cooled tube, F/0.91, table 4

- lens: US4810075A/table-4
- source: US4810075A
- example: Table 4, in text.md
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
| 1 | 70.9496 | 14.63 | 1.4936 | asphere |
| 2 | 1107.02 | 25.207 | air | asphere |
| 3 | 72.222 | 22.5 | 1.4936 | asphere |
| 4 | -95.489 | 30.157 | air | asphere |
| 5 | -52.27 | 1.97 | 1.4936 | asphere |
| 6 | infinity | 3 | 1.41 | cooling liquid |
| 7 | infinity | 5 | 1.5403 | glass plate |
| 8 | infinity | 5 | 1.41 | cooling liquid |
| 9 | infinity | 12.5 | 1.5403 | front glass of the tube |
| 10 | -119.63 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.9538 | -1.0394E-06 | -3.9561E-10 | -6.1818E-13 | 1.3579E-16 |
| 2 | -6765.97 | -8.5949E-07 | -7.3452E-10 | -2.3077E-14 | 1.7486E-17 |
| 3 | 0.6569 | -8.5919E-07 | 2.1075E-09 | -1.8443E-12 | 7.3579E-16 |
| 4 | -8.229 | -3.8532E-07 | 1.0584E-10 | -6.7188E-14 | 1.644E-16 |
| 5 | -0.165 | -4.8377E-06 | -2.9381E-09 | 2.3241E-12 | -1.6001E-15 |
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
- Asphere of S2: the minus of A6 = -7.3452E-10 is missing in the text. The other examples have it,
  and only with it the light meets in one point.
- The patent numbers the surfaces S1, S2, S3, S4, S5 and so on.
- The table was read by an AI from the text of the patent and traced before it was taken.

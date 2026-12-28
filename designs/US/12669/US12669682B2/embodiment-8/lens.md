# Camera lens, 6 elements, 11.84 mm, f/1.92

- lens: US12669682B2/embodiment-8
- source: US12669682B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.84
- f_number: 1.92
- half_field_deg: 23.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 11.84 mm at f/1.92, with a half field of 23.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.298 | air | stop |
| 2 | 3.6187 | 1.882 | 1.545 / 56.1 | element 1, asphere |
| 3 | 6.7674 | 0.049 | air | asphere |
| 4 | 15.5016 | 0.34 | 1.671 / 17.8 | element 2, asphere |
| 5 | 5.6506 | 0.138 | air | asphere |
| 6 | 1.9744 | 0.498 | 1.568 / 38.1 | element 3, asphere |
| 7 | 2.3656 | 0.911 | air | asphere |
| 8 | infinity | 1.057 | air |  |
| 9 | -6.7666 | 0.343 | 1.686 / 16.9 | element 4, asphere |
| 10 | -9.2179 | 0.611 | air | asphere |
| 11 | -1.8475 | 0.557 | 1.58 / 33.3 | element 5, asphere |
| 12 | -1.8884 | -0.302 | air | asphere |
| 13 | infinity | 0.332 | air |  |
| 14 | 6.4559 | 1.007 | 1.552 / 48.6 | element 6, asphere |
| 15 | 7.1835 | 2 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 3.159 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.321959 | 7.41608253E-04 | -1.31693246E-03 | 1.63511075E-03 | -1.26607316E-03 | 6.70211838E-04 | -2.52319863E-04 | 6.90768916E-05 |
| 3 | 0 | -2.25625539E-02 | -1.23020342E-02 | 4.03101237E-02 | -4.27654393E-02 | 2.69938281E-02 | -1.14451357E-02 | 3.42232579E-03 |
| 4 | 0 | -6.53447381E-04 | -1.24235058E-03 | 2.05447433E-02 | -2.66128886E-02 | 1.79261044E-02 | -7.66897152E-03 | 2.22082321E-03 |
| 5 | 0 | -2.72364732E-02 | 4.78066426E-02 | -3.4508546E-02 | 1.16460579E-02 | 1.71970717E-03 | -4.04371948E-03 | 2.23497798E-03 |
| 6 | -1 | -6.15189856E-02 | 5.31749633E-02 | -5.08938393E-02 | 4.4507921E-02 | -3.45716971E-02 | 2.22292931E-02 | -1.11088407E-02 |
| 7 | -0.970921 | -1.23703712E-02 | 1.27114301E-02 | -4.56888225E-02 | 9.31645374E-02 | -1.19901087E-01 | 1.04569601E-01 | -6.4197184E-02 |
| 9 | 0 | -2.05795476E-02 | -4.28493969E-03 | -1.26003921E-03 | 1.64893055E-02 | -3.4171294E-02 | 4.00605594E-02 | -3.09457893E-02 |
| 10 | 0 | -1.65726507E-02 | -5.91376118E-03 | 4.2647057E-03 | 1.30027827E-03 | -6.3916515E-03 | 7.39249639E-03 | -5.03462424E-03 |
| 11 | -1 | 4.47782168E-02 | -3.69395893E-02 | 1.28879132E-02 | 1.41998496E-02 | -2.80908529E-02 | 2.51441409E-02 | -1.45181111E-02 |
| 12 | -1 | 1.12233118E-02 | -6.29415471E-03 | 1.24421309E-03 | 2.9526756E-03 | -3.7298062E-03 | 2.41003871E-03 | -1.00589245E-03 |
| 14 | 0 | -4.59264136E-02 | 1.66876217E-02 | -5.09447372E-03 | 7.52226081E-04 | 1.95073984E-04 | -1.6046288E-04 | 5.27190982E-05 |
| 15 | 0 | -3.74668897E-02 | 1.18315694E-02 | -4.58413768E-03 | 1.68744215E-03 | -5.38341093E-04 | 1.39631561E-04 | -2.83546102E-05 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | -1.388553E-05 | 2.04641991E-06 | -2.18178962E-07 | 1.63444964E-08 | -8.14308973E-10 | 2.41765458E-11 | -3.23054273E-13 |
| 3 | -7.37393385E-04 | 1.15090709E-04 | -1.28984413E-05 | 1.01178635E-06 | -5.27290668E-08 | 1.63962595E-09 | -2.30155492E-11 |
| 4 | -4.43299194E-04 | 6.02578541E-05 | -5.29339677E-06 | 2.56733445E-07 | -2.29337778E-09 | -3.82023703E-10 | 1.36084366E-11 |
| 5 | -7.27093572E-04 | 1.56536217E-04 | -2.28150504E-05 | 2.21100192E-06 | -1.34453422E-07 | 4.51091589E-09 | -5.9749494E-11 |
| 6 | 4.15942139E-03 | -1.14215082E-03 | 2.2541665E-04 | -3.10235835E-05 | 2.82103284E-06 | -1.52115844E-07 | 3.67910548E-09 |
| 7 | 2.82724843E-02 | -8.97545838E-03 | 2.03646668E-03 | -3.22000439E-04 | 3.36856265E-05 | -2.09410628E-06 | 5.85229746E-08 |
| 9 | 1.65905668E-02 | -6.28352789E-03 | 1.67673399E-03 | -3.08306464E-04 | 3.71511266E-05 | -2.63816807E-06 | 8.35967712E-08 |
| 10 | 2.29598079E-03 | -7.27901683E-04 | 1.60822228E-04 | -2.42205768E-05 | 2.36049341E-06 | -1.33461682E-07 | 3.30083576E-09 |
| 11 | 5.83938017E-03 | -1.67449506E-03 | 3.41524593E-04 | -4.83760145E-05 | 4.51629489E-06 | -2.49348263E-07 | 6.15284606E-09 |
| 12 | 2.90972968E-04 | -6.0243451E-05 | 9.01268818E-06 | -9.61076598E-07 | 6.97521439E-08 | -3.09596128E-09 | 6.33474446E-11 |
| 14 | -1.09699501E-05 | 1.57090252E-06 | -1.57437024E-07 | 1.08809205E-08 | -4.94814118E-10 | 1.33334412E-11 | -1.6131505E-13 |
| 15 | 4.40195542E-06 | -5.12274306E-07 | 4.36715427E-08 | -2.63616937E-09 | 1.06399023E-10 | -2.57026172E-12 | 2.80539669E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.84 | mm | 0.0474 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.79 | mm | 0.0943 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.44 | mm | 0.108 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.39 | mm | 0.115 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -39.35 | mm | 0.315 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 36.82 | mm | 0.295 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 77.46 | mm | 0.62 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

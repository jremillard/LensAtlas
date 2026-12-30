# Camera lens, 5 elements, 11.662 mm, f/2.89

- lens: US11243378B2/embodiment-2
- source: US11243378B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.662
- f_number: 2.89
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It has 5
elements and 10 aspheric surfaces. The focal length is 11.662 mm at f/2.89, with a half field of 14
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.795563 | 1.894214 | 1.6855 / 54.62 | element 1, asphere |
| 2 | 11.10133 | 1.306691 | air | asphere |
| 3 | infinity | 0.2941134 | air | stop |
| 4 | -2.96902 | 0.3082121 | 1.6606 / 20.401 | element 2, asphere |
| 5 | 5.077025 | 0.0618987 | air | asphere |
| 6 | 3.483001 | 0.736 | 1.5352 / 56.115 | element 3, asphere |
| 7 | 31.74468 | 0.2892055 | air | asphere |
| 8 | 4.129894 | 1.115346 | 1.6606 / 20.401 | element 4, asphere |
| 9 | -11.4799 | 0.5321955 | air | asphere |
| 10 | -26.4462 | 0.316 | 1.5352 / 56.115 | element 5, asphere |
| 11 | 6.738203 | 0.7317082 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.167 |  |
| 13 | infinity | 4.015623 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.087906 | -5.9329228E-04 | -8.3763211E-05 | -2.1835937E-05 |
| 2 | 0 | -1.9687611E-03 | -2.3887534E-04 | -1.4231378E-04 |
| 4 | 0 | 2.2214914E-02 | -2.71363E-03 | -1.2769314E-03 |
| 5 | 0.399185 | -1.9076063E-03 | -4.9142868E-03 | 5.4248174E-04 |
| 6 | -1.167994 | -4.1356655E-03 | -4.4304788E-03 | 1.7735699E-03 |
| 7 | -111.241 | -6.8603438E-04 | 5.026676E-03 | 9.3753249E-04 |
| 8 | -6.467702 | -8.8230531E-03 | 3.2394191E-03 | 9.125238E-04 |
| 9 | -106.4059 | -7.890729E-03 | 1.4426247E-03 | 7.4661411E-04 |
| 10 | -154.9735 | -1.7036689E-02 | 2.8088999E-03 | 0 |
| 11 | -22.57639 | -1.0189887E-02 | 2.7762644E-03 | -7.1152055E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.662 | mm | 0.0466 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.793 | mm | 0.0223 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -10 | mm | 0.08 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power |  | 5.047 | mm | 0.0202 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Camera lens, 5 elements, 4.72 mm

- lens: US9753248B2/example-1
- source: US9753248B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.72
- f_number: 1.9
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 4.72 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.5514 | 1 | 1.755 / 52.3 | element 1 |
| 2 | 2.9077 | 2.3634 | air |  |
| 3 | 6.9456 | 3.8 | 1.83481 / 42.7 | element 2 |
| 4 | -6.31 | -0.0001 | air |  |
| 5 | infinity | 1.9999 | air | stop |
| 6 | -2.4487 | 0.75 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 4.959 | 0.1571 | air | asphere |
| 8 | 4.194 | 1.7564 | 1.53156 / 55.1 | element 4, asphere |
| 9 | -6.2562 | 0.2276 | air | asphere |
| 10 | 3.1686 | 2 | 1.53156 / 55.1 | element 5, asphere |
| 11 | 138.7569 | 3 | air | asphere |
| 12 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.5551 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -0.9992579 | -5.9699053E-03 | 1.2285999E-02 | 5.2852114E-04 | -1.1817423E-03 | -3.169726E-04 | 8.3400684E-05 | 4.9550436E-05 |
| 7 | -0.9997449 | -1.8225893E-02 | -1.2743416E-03 | 2.1001903E-03 | -2.5437616E-04 | 2.8618879E-05 | -1.656013E-04 | 7.7232049E-05 |
| 8 | -4.1563617 | -1.285497E-02 | 4.6648189E-03 | -4.7518218E-04 | -2.2830706E-04 | -1.0100047E-04 | 1.1928912E-05 | 4.691223E-05 |
| 9 | 0.1347605 | 1.7143856E-05 | 8.5589186E-07 | -2.3214484E-07 | -1.8786133E-07 | -9.209263E-08 | -3.9254609E-08 | -1.5472616E-08 |
| 10 | -0.9999628 | -5.7459346E-04 | -7.3695708E-03 | 1.1629444E-03 | 3.5098824E-04 | -1.1651076E-04 | 1.1208749E-05 | 3.9103025E-09 |
| 11 | -1 | 8.3195182E-07 | -6.9247075E-07 | -3.0529328E-07 | -1.0906156E-07 | -3.6960727E-08 | -1.2137078E-08 | -3.6629166E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -3.1125574E-05 | 1.5792802E-07 | 7.3132492E-08 | 3.3802332E-08 | 1.5690506E-08 | 7.5854571E-09 | 4.0506593E-09 |
| 7 | -1.4417842E-05 | -7.0210485E-09 | -4.6211652E-09 | -3.295512E-09 | 7.1075424E-10 | 1.2754357E-09 | -9.8528726E-10 |
| 8 | -1.3895009E-05 | 3.8336713E-09 | -3.1384589E-09 | -1.5562406E-09 | -6.842965E-10 | 2.8261117E-11 | -5.5729578E-11 |
| 9 | -5.3182724E-09 | -6.8768428E-10 | 4.9499798E-10 | 4.1213895E-11 | 7.6276887E-11 | 9.7878385E-12 | 8.6211386E-12 |
| 10 | 1.1104387E-09 | 8.8476122E-11 | 1.9041671E-11 | 7.4608491E-11 | 3.2966795E-12 | 6.5223269E-13 | 4.5948785E-13 |
| 11 | 5.5599857E-10 | -9.8929181E-11 | 2.2710007E-11 | -5.0423555E-11 | 8.9045797E-14 | -1.8818889E-12 | -1.8651067E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | 2.6500365E-09 | 2.5811335E-09 | 2.2452842E-09 | 1.2774701E-09 |
| 7 | 1.5064491E-11 | -2.8489677E-12 | 5.2905083E-12 | -3.823931E-12 |
| 8 | -8.6938235E-11 | -3.3728922E-11 | -1.5742408E-11 | -5.3536597E-12 |
| 9 | 1.377935E-12 | 2.8313804E-13 | 3.4962371E-13 | 8.8488943E-14 |
| 10 | 8.1697421E-14 | 2.1089862E-14 | 2.6327407E-14 | 4.1528361E-15 |
| 11 | -3.6879402E-13 | -1.8685196E-14 | 3.9823042E-16 | -4.0839575E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.72 | mm | 0.0189 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

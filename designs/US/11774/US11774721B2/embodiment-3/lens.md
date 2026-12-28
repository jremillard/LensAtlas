# Miniature camera lens, 10 elements, 7.59 mm, f/1.7

- lens: US11774721B2/embodiment-3
- source: US11774721B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.59
- f_number: 1.7
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing unit and electronic device". It has 10 elements and 20 aspheric surfaces.
The focal length is 7.59 mm at f/1.7, with a half field of 38.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.79 | air | stop |
| 2 | 3.4511 | 1.358 | 1.544 / 56 | element 1, asphere |
| 3 | -192.5595 | 0.096 | air | asphere |
| 4 | 17.8294 | 0.25 | 1.679 / 18.4 | element 2, asphere |
| 5 | 5.775 | 0.427 | air | asphere |
| 6 | infinity | 0.117 | air |  |
| 7 | 17.2054 | 0.285 | 1.679 / 18.4 | element 3, asphere |
| 8 | -220.9701 | 0.065 | air | asphere |
| 9 | -24.2502 | 0.368 | 1.544 / 56 | element 4, asphere |
| 10 | -15.1558 | 0.02 | air | asphere |
| 11 | -13.995 | 0.25 | 1.65 / 21.8 | element 5, asphere |
| 12 | 67.9498 | 0.197 | air | asphere |
| 13 | 114.5049 | 0.52 | 1.57 / 60.1 | element 6, asphere |
| 14 | 57.8323 | 0.326 | air | asphere |
| 15 | 16.7922 | 0.645 | 1.544 / 56 | element 7, asphere |
| 16 | 26.5715 | 0.428 | air | asphere |
| 17 | 6.5163 | 0.756 | 1.544 / 56 | element 8, asphere |
| 18 | -296.7359 | 0.637 | air | asphere |
| 19 | 5.2238 | 0.622 | 1.544 / 56 | element 9, asphere |
| 20 | 4.5775 | 0.595 | air | asphere |
| 21 | -12.5418 | 0.7 | 1.544 / 56 | element 10, asphere |
| 22 | 5.8594 | 0.5 | air | asphere |
| 23 | infinity | 0.21 | 1.517 / 64.2 |  |
| 24 | infinity | 0.281 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.693622 | 2.1040748E-03 | 1.1394927E-04 | 9.1167594E-06 | -1.1362586E-05 | 2.2413334E-06 | -3.5245438E-07 | 0 |
| 3 | 19.2028 | 1.7154016E-02 | -1.2377233E-02 | 5.4547625E-03 | -1.4536966E-03 | 2.0919665E-04 | -1.2525731E-05 | 0 |
| 4 | 20 | 2.0023106E-02 | -1.8794437E-02 | 9.6054581E-03 | -2.7224383E-03 | 4.1942697E-04 | -2.5727279E-05 | 0 |
| 5 | 2.62346 | 5.124974E-03 | -1.0558041E-02 | 5.7662557E-03 | -1.648984E-03 | 2.4147307E-04 | -1.1405366E-05 | 0 |
| 7 | -99 | -9.59839E-03 | -4.5914162E-03 | -4.6654244E-04 | 8.6445327E-04 | -1.5328922E-04 | 6.0370691E-06 | 0 |
| 8 | -38.5194 | -3.488808E-03 | -1.8057139E-02 | 1.1983814E-02 | -5.0406252E-03 | 1.5032374E-03 | -2.4357356E-04 | 1.5565825E-05 |
| 9 | 12.9649 | 9.5889614E-03 | -2.0467177E-02 | 1.7812236E-02 | -8.8809826E-03 | 2.4203599E-03 | -3.3180247E-04 | 1.7940525E-05 |
| 10 | 36.3131 | 3.0348533E-03 | -6.5282125E-03 | 5.481487E-03 | -3.2332909E-03 | 1.0293649E-03 | -1.5515402E-04 | 8.6591634E-06 |
| 11 | 16.8082 | 7.4433359E-03 | -6.4603409E-03 | -8.632842E-04 | 1.7144564E-03 | -4.8652112E-04 | 5.2199152E-05 | -1.7626932E-06 |
| 12 | 0 | 1.2618613E-02 | -9.2870463E-03 | 1.9504078E-03 | -9.6145535E-06 | -6.6470756E-05 | 1.1431493E-05 | -6.1460588E-07 |
| 13 | 0 | 2.0344908E-03 | -1.2025706E-02 | 9.2193328E-03 | -4.6473392E-03 | 1.3620796E-03 | -2.1877486E-04 | 1.8220881E-05 |
| 14 | 0 | -2.2126505E-03 | -1.511805E-02 | 1.1361904E-02 | -5.2062148E-03 | 1.4974669E-03 | -2.6927294E-04 | 2.9656174E-05 |
| 15 | 0 | 6.4619171E-04 | -1.3993869E-02 | 7.8622697E-03 | -2.8724031E-03 | 6.5917974E-04 | -9.3288114E-05 | 7.3981358E-06 |
| 16 | 0 | -1.948668E-03 | -1.4436232E-02 | 8.4150632E-03 | -3.1389435E-03 | 7.7045841E-04 | -1.2236366E-04 | 1.1912959E-05 |
| 17 | -2.54938 | 8.3928018E-03 | -1.1942546E-02 | 5.9182424E-03 | -2.0236562E-03 | 4.5216016E-04 | -6.6749317E-05 | 6.5399892E-06 |
| 18 | 0 | 6.5537136E-03 | -6.1657095E-03 | 3.04872E-03 | -1.010228E-03 | 2.0253579E-04 | -2.5289789E-05 | 1.9911913E-06 |
| 19 | -0.670741 | -2.2218851E-02 | -2.4616693E-03 | 3.8475133E-04 | 2.1849288E-04 | -9.5116901E-05 | 1.6912108E-05 | -1.6341017E-06 |
| 20 | -1.31026 | -9.5240758E-03 | -4.5989082E-03 | 1.1957998E-03 | -8.2463116E-05 | -1.298048E-05 | 3.4166423E-06 | -3.5859996E-07 |
| 21 | -50.576 | -9.0888064E-03 | -2.9612207E-03 | 1.6068741E-03 | -3.0861898E-04 | 3.3318852E-05 | -2.2630372E-06 | 1.0056072E-07 |
| 22 | 0 | -1.1326937E-02 | -3.1526269E-03 | 1.5881425E-03 | -3.2951656E-04 | 4.1262487E-05 | -3.4218414E-06 | 1.945974E-07 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 | 0 | 0 |
| 13 | -6.2682644E-07 | 0 | 0 | 0 | 0 |
| 14 | -1.8276116E-06 | 4.7892788E-08 | 0 | 0 | 0 |
| 15 | -2.4758252E-07 | 0 | 0 | 0 | 0 |
| 16 | -6.3631727E-07 | 1.4185254E-08 | 0 | 0 | 0 |
| 17 | -4.1677487E-07 | 1.5856116E-08 | -2.7333915E-10 | 0 | 0 |
| 18 | -9.6125274E-08 | 2.5928793E-09 | -2.982433E-11 | 0 | 0 |
| 19 | 8.952825E-08 | -2.619535E-09 | 3.1872167E-11 | 0 | 0 |
| 20 | 2.1854333E-08 | -8.0682025E-10 | 1.6812144E-11 | -1.5215188E-13 | 0 |
| 21 | -2.9256133E-09 | 5.3735805E-11 | -5.6515811E-13 | 2.5909838E-15 | 0 |
| 22 | -7.6478237E-09 | 2.0461468E-10 | -3.5632424E-12 | 3.6464872E-14 | -1.6657361E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.59 | mm | 0.0304 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.25 | mm | 0.05 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.68 | mm | 0.101 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 23.51 | mm | 0.188 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 73.24 | mm | 0.586 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.84 | mm | 0.143 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -205.68 | mm | 1.65 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 81.96 | mm | 0.656 | printed | TABLE-US-00006 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 11.73 | mm | 0.0938 | printed | TABLE-US-00006 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -102.9 | mm | 0.823 | printed | TABLE-US-00006 or the text next to it |
| f_element10 | focal length of element 10 in air |  | -7.24 | mm | 0.0579 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

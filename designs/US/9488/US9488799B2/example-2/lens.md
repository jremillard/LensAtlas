# Miniature camera lens, 6 elements, 4.056 mm, f/2.05

- lens: US9488799B2/example-2
- source: US9488799B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.056
- f_number: 2.05
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 6 elements and 12 aspheric surfaces. The focal length is 4.056 mm at
f/2.05, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.125 | air | stop |
| 2 | 1.83492 | 0.592 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -25.24557 | 0.068 | air | asphere |
| 4 | 4.5509 | 0.261 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 1.81762 | 0.328 | air | asphere |
| 6 | 4.95919 | 0.472 | 1.54488 / 54.87 | element 3, asphere |
| 7 | 20.00628 | 0.328 | air | asphere |
| 8 | -4.12899 | 0.364 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.23398 | 0.062 | air | asphere |
| 10 | -1.12774 | 0.262 | 1.6335 / 23.62 | element 5, asphere |
| 11 | -1.26964 | 0.432 | air | asphere |
| 12 | -25.52587 | 0.445 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 1.53372 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.567 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.4467392 | -3.8943224E-02 | 1.39947E-01 | -5.507206E-01 | 1.2265773E+00 | -1.6160312E+00 | 8.9819414E-01 | 6.1053294E-01 |
| 3 | -8.6600213 | -8.9764909E-02 | -1.0602546E-01 | -1.452772E+00 | 1.1542032E+01 | -2.65731E+01 | 2.2119958E+01 | 6.5775008E+00 |
| 4 | -23.363096 | -2.8609278E-01 | 6.7655143E-02 | 7.1530896E-01 | -3.6090152E-02 | 2.3674408E-01 | -4.5163318E+00 | 7.0821581E+00 |
| 5 | -8.1961004 | -1.2584634E-01 | 1.5404573E-01 | 2.4103968E-01 | -8.6278585E-02 | -2.286412E-01 | -5.7780941E-01 | 1.5280984E+00 |
| 6 | 11.037596 | -2.5152312E-01 | 5.807501E-01 | -1.4413213E+00 | 1.3697574E+00 | 1.6918167E+00 | -5.1247514E+00 | 3.1736032E+00 |
| 7 | -16.364657 | -2.3955984E-01 | 6.3758944E-01 | -8.9155919E-01 | -1.9723998E+00 | 7.5300226E+00 | -8.7873304E+00 | 4.7732648E+00 |
| 8 | -289.55226 | -8.8365184E-01 | 1.8300354E+00 | -3.3215545E-01 | -4.786718E+00 | 5.6894264E+00 | 2.3013927E+00 | -5.4334338E+00 |
| 9 | -0.28025454 | -4.3897036E-01 | 2.803591E+00 | -3.5582531E+00 | -2.3154184E+00 | 7.4525563E+00 | -2.3720636E+00 | -3.1109853E+00 |
| 10 | -3.8783606 | -1.6069154E-01 | 1.3945501E+00 | -9.0169976E-01 | -3.3642888E+00 | 4.2546084E+00 | 3.308875E-01 | -2.0767695E+00 |
| 11 | -0.958009249 | 2.3726578E-01 | 2.9802902E-01 | -4.7355517E-01 | -3.0939274E-01 | 2.3236916E-01 | 5.7257965E-01 | -6.5065633E-01 |
| 12 | 8.9997264 | -1.5022804E-01 | 3.956232E-02 | 4.7996412E-03 | 4.1815478E-03 | -1.5078215E-03 | 1.2748726E-04 | 1.0054042E-03 |
| 13 | -6.6618685 | -2.1870816E-01 | 2.1035878E-01 | -8.9366587E-02 | 3.0710304E-03 | 1.5166199E-02 | -7.7793413E-03 | 1.762518E-03 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -1.2986121E+00 | 7.2414677E-02 | 1.7158505E+00 | -1.8827576E+00 | 7.460815E-01 | -7.2487223E-02 |
| 3 | -1.9501854E+01 | 1.3874847E-01 | 1.2218752E+01 | -2.0679942E+00 | -4.8566952E+00 | 2.0034241E+00 |
| 4 | -4.8568945E+00 | 1.9520487E-01 | 9.2448952E+00 | -1.6947004E+01 | 1.2208247E+01 | -3.1515871E+00 |
| 5 | -9.5076015E-01 | -1.4672111E+00 | 4.1344726E+00 | -4.3797962E+00 | 2.2543529E+00 | -4.6404218E-01 |
| 6 | 2.5395234E-01 | 1.7096722E+00 | -2.5501053E+00 | -1.5689032E+00 | 2.9913958E+00 | -9.8101571E-01 |
| 7 | -4.6230522E+00 | 6.0236686E+00 | -1.1011868E+00 | -3.5758701E+00 | 2.5264034E+00 | -4.8913677E-01 |
| 8 | -1.6116062E+00 | 2.4539803E+00 | 2.4124379E+00 | -8.2087823E-01 | -1.887579E+00 | 8.740983E-01 |
| 9 | -7.0911478E-01 | 5.341766E+00 | -3.5181668E+00 | 1.6789235E-01 | 5.4600042E-01 | -1.4167484E-01 |
| 10 | 2.4505719E-01 | 4.9640765E-01 | -6.0060685E-01 | 8.301805E-01 | -5.1412114E-01 | 1.0653191E-01 |
| 11 | 4.058919E-01 | -3.3046994E-01 | 2.1581691E-01 | -7.4279121E-02 | 1.1572E-02 | -5.6932469E-04 |
| 12 | 6.500606E-04 | -8.3213522E-04 | 8.4110837E-05 | -2.0085598E-05 | 4.137686E-05 | -8.61332E-06 |
| 13 | -2.8745639E-04 | 2.9292969E-04 | -2.6502137E-04 | 1.1453377E-04 | -2.420957E-05 | 2.0413745E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.056 | mm | 0.0162 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.106 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

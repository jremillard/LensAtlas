# Zoom lens, 13 elements, 18.26 to 52.58 mm, f/3.67 to 5.51

- lens: US9122044B2/example-5
- source: US9122044B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.26 to 52.58
- f_number: 3.67 to 5.51
- half_field_deg: 39.9 to 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and imaging apparatus". It has 13
elements and 6 aspheric surfaces. The focal length is 18.26 to 52.58 mm at f/3.67 to 5.51, with a
half field of 39.9 to 14.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.26 | 3.67 | 39.9 | 0.6 | 14.64 | 6.03 | 3.22 | 2.40376 |
| 2 | 30.98 | 4.5 | 23.7 | 12.5 | 8.19 | 4.98 | 13.66 | 2.400417 |
| 3 | 52.58 | 5.51 | 14.3 | 23.81 | 3.43 | 9.64 | 22.07 | 2.408562 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.7298 | 1.36 | 1.92286 / 18.9 | element 1 |
| 2 | 36.7596 | 5.85 | 1.83481 / 42.73 | element 2 |
| 3 | 355.71 | d3 | air |  |
| 4 | 456.2759 | 1 | 1.6271 / 40.83 | element 3 |
| 5 | 9.6536 | 5.5 | air |  |
| 6 | -70.8788 | 1.05 | 1.69098 / 52.95 | element 4, asphere |
| 7 | 29.855 | 1 | air | asphere |
| 8 | 20.614 | 2.5 | 1.92286 / 18.9 | element 5 |
| 9 | 67.7014 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 14.3213 | 2.88 | 1.80348 / 40.44 | element 6, asphere |
| 12 | 54.4016 | 1.57 | air | asphere |
| 13 | 214748.3648 | 0.71 | 1.7161 / 30.82 | element 7 |
| 14 | 12.0887 | 4 | 1.497 / 81.54 | element 8 |
| 15 | -12.1062 | 2.81 | air |  |
| 16 | -27.6133 | 1 | 1.51999 / 51.25 | element 9, asphere |
| 17 | 37.9995 | d17 | air | asphere |
| 18 | 66.5261 | 1.8 | 1.81999 / 46 | element 10 |
| 19 | -139.2235 | 2.5 | air |  |
| 20 | 187.4324 | 0.81 | 1.90278 / 35.4 | element 11 |
| 21 | 17.9998 | 3.85 | 1.56723 / 43.14 | element 12 |
| 22 | -1907.735 | d22 | air |  |
| 23 | 536.0187 | 3.6 | 1.76323 / 47.46 | element 13 |
| 24 | -52.813 | 11.83 | air |  |
| 25 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 1.1404379E-03 | -4.0530378E-04 | 1.2251518E-04 | -1.4324617E-05 | 5.6343956E-08 | 5.3689092E-08 | 2.8954438E-09 |
| 7 | 0 | 6.4748482E-04 | -1.4728231E-04 | 4.1900305E-05 | -2.1868481E-06 | -7.3052346E-07 | 9.184903E-09 | 8.6426579E-09 |
| 11 | 0 | 6.2992361E-05 | 4.3212946E-05 | 4.663001E-05 | -7.6797404E-06 | -1.7737598E-06 | 9.2535946E-07 | -1.0316257E-07 |
| 12 | 0 | 6.5374491E-05 | 2.7205562E-04 | -4.5632282E-05 | 2.8965538E-05 | -5.7690368E-06 | 2.7107102E-07 | -7.5510848E-09 |
| 16 | 0 | 7.4452347E-05 | 1.8620705E-04 | -2.1439399E-05 | 6.7565058E-07 | 5.2597928E-08 | 6.8975355E-10 | -8.4748976E-11 |
| 17 | 0 | 3.1336586E-04 | 1.1862734E-04 | -1.6561513E-05 | 8.7189304E-07 | -9.1035594E-09 | -4.1110003E-10 | 1.2280839E-12 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -7.8921347E-11 | -1.9208812E-11 | -1.63522E-12 | -3.3472372E-14 | -3.9561887E-15 | -9.1694323E-16 | -7.5834266E-17 |
| 7 | 6.6013544E-10 | -2.5517701E-11 | -1.1351279E-11 | -1.2245348E-12 | -1.3047728E-14 | 1.2104295E-14 | 1.991428E-15 |
| 11 | 2.4432437E-09 | -9.8901243E-10 | 1.3286896E-11 | 3.1498485E-11 | 3.7355152E-12 | -3.3454255E-13 | -7.666002E-14 |
| 12 | 1.9720358E-08 | -3.2093721E-10 | -4.9627441E-10 | -7.1908018E-11 | 7.3111257E-12 | 6.0579228E-12 | -8.0600542E-13 |
| 16 | -1.8368209E-11 | -3.1367409E-12 | -5.8875751E-13 | -1.0413319E-13 | 3.1457723E-15 | -2.9586408E-15 | 1.6077504E-15 |
| 17 | -3.1821206E-13 | -6.3746054E-13 | -2.5249199E-13 | -5.7380436E-14 | -1.9364481E-14 | -1.9828754E-15 | -1.0507941E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -1.6160264E-17 | 5.6159233E-18 | 6.4581467E-19 | -6.7408628E-20 |
| 7 | 1.0144906E-16 | -1.7216237E-17 | -3.0611317E-18 | 2.2927421E-19 |
| 11 | -1.5173041E-14 | 2.1571704E-16 | 5.9777065E-16 | -4.2111426E-17 |
| 12 | -1.765983E-14 | -1.1260776E-15 | 1.3705583E-15 | -8.3201043E-17 |
| 16 | 8.7070923E-16 | 1.2517194E-16 | -7.9762503E-18 | 8.8892136E-18 |
| 17 | 2.8333392E-16 | 1.3508201E-16 | 4.8953295E-18 | -2.9590532E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.26 | mm | 0.073 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 30.98 | mm | 0.124 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 52.58 | mm | 0.21 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

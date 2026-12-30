# Camera lens, 7 elements, 24.08 mm, f/1.98

- lens: US7443612B2/embodiment-2
- source: US7443612B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.08
- f_number: 1.98
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Compact large aperture wide-angle lens and
camera including compact large aperture wide-angle lens". It has 7 elements and 4 aspheric surfaces.
The focal length is 24.08 mm at f/1.98, with a half field of 41.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.98 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.28 | 0.9 | 1.834 / 37.3 | element 1 |
| 2 | -261.77 | 0.1 | air |  |
| 3 | 11.83 | 4.35 | 1.835 / 43 | element 2 |
| 4 | -19.29 | 1.3 | 1.76182 / 26.6 | element 3 |
| 5 | 145.72 | 1.96 | air |  |
| 6 | 25.52 | 1.3 | 1.68893 / 31.1 | element 4, asphere |
| 7 | 20.02 | 1.99 | air | asphere |
| 8 | -45.2 | 4 | 1.58913 / 61.3 | element 5 |
| 9 | -10.58 | 2.05 | air |  |
| 10 | -65.56 | 2.8 | 1.49023 / 57.5 | element 6, asphere |
| 11 | -211.15 | 1.41 | air | asphere |
| 12 | -13.78 | 1 | 1.5168 / 64.2 | element 7 |
| 13 | 94.97 | 7.87422 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1.0867781 | -7.2102825E-05 | -1.2745730E-04 | -1.7996678E-04 | 3.8972920E-05 | -6.0963747E-06 | 3.6036021E-07 | 2.4760919E-08 |
| 7 | -1.1761413 | 5.9970773E-05 | -8.3128491E-05 | 3.2361594E-05 | -3.0872271E-05 | 6.4823636E-06 | -4.5025273E-07 | -7.2990527E-09 |
| 10 | -1.7463096 | 1.3965068E-03 | -1.0269541E-03 | 1.3973523E-04 | -8.7167744E-06 | -1.9469196E-06 | 5.6424014E-07 | -5.8539934E-08 |
| 11 | 0.1897726 | 3.1824487E-03 | -1.7966044E-03 | 3.2616692E-04 | -3.9207206E-05 | 2.8183783E-06 | -2.4860883E-07 | 3.24078342E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -2.9989610E-09 | 1.5955927E-10 | 6.5081821E-12 | 7.7625823E-14 | -1.5549864E-14 | -3.0010563E-15 | -2.8452680E-16 |
| 7 | 3.7397412E-09 | 4.0519913E-11 | -1.6685105E-12 | -8.1520316E-13 | -3.2369916E-14 | -1.7624550E-15 | -2.9452853E-16 |
| 10 | 2.9001334E-09 | -9.8223455E-11 | -2.1537340E-12 | 1.1070132E-13 | 3.3987027E-14 | 3.2895031E-15 | 2.8251477E-16 |
| 11 | -2.1304301E-09 | 4.4223254E-11 | -1.7609585E-12 | -1.8780084E-13 | 2.2572632E-15 | -2.4738071E-16 | 1.6679031E-16 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -2.3837890E-17 | -1.7594329E-18 | -8.8111650E-20 | 5.4746412E-21 |
| 7 | -2.7537973E-17 | -8.6692271E-19 | -1.5697868E-20 | 6.1339085E-21 |
| 10 | -1.3606491E-18 | 7.7955027E-19 | -2.7468082E-19 | -2.4315024E-20 |
| 11 | 4.9854376E-17 | -3.6054477E-18 | -1.4060856E-19 | 9.1141513E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.08 | mm | 0.0963 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 7.87 | mm | 0.0315 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text puts the stop between the second and the third lens group, without a distance.

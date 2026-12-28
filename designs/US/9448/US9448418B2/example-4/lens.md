# Zoom lens, 12 elements, 16.5 to 48.59 mm, f/3.6 to 5.76

- lens: US9448418B2/example-4
- source: US9448418B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 48.59
- f_number: 3.6 to 5.76
- half_field_deg: 44.9 to 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 6 aspheric surfaces. The focal length is 16.5 to 48.59 mm at f/3.6 to 5.76, with a half
field of 44.9 to 16.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 16.5 | 3.6 | 44.9 | 0.7 | 14.35 | 2.2 | 2.37459 |
| 2 | 27.99 | 4.57 | 27.5 | 7.97 | 7.39 | 13.28 | 2.378259 |
| 3 | 48.59 | 5.76 | 16.1 | 21.38 | 3.12 | 25.02 | 2.365535 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.0204 | 1.36 | 1.92286 / 18.9 | element 1 |
| 2 | 35.444 | 5.2 | 1.83481 / 42.73 | element 2 |
| 3 | 169.7109 | d3 | air |  |
| 4 | 46.1295 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 10.3417 | 6.2 | air |  |
| 6 | -77.7133 | 1.05 | 1.58063 / 59.15 | element 4, asphere |
| 7 | 24.4564 | 0.1 | air | asphere |
| 8 | 18.7277 | 2.5 | 1.94595 / 17.98 | element 5 |
| 9 | 42.0003 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 21.9513 | 3.3 | 1.80348 / 40.44 | element 6, asphere |
| 12 | -90.2615 | 1.82 | air | asphere |
| 13 | infinity | 0.71 | 1.8 / 29.84 | element 7 |
| 14 | 13.6541 | 4.71 | 1.497 / 81.54 | element 8 |
| 15 | -13.6541 | 2.2 | air |  |
| 16 | -77.0729 | 1 | 1.58063 / 59.15 | element 9, asphere |
| 17 | 48.5929 | 5.2 | air | asphere |
| 18 | 53.1272 | 3.1 | 1.618 / 63.33 | element 10 |
| 19 | -29.6603 | 3.6 | air |  |
| 20 | -17.9241 | 0.8 | 1.53172 / 48.84 | element 11 |
| 21 | infinity | d21 | air |  |
| 22 | infinity | 2.8 | 1.71299 / 53.87 | element 12 |
| 23 | -75.5885 | 11.95 | air |  |
| 24 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 2.967213E-04 | -5.4955966E-04 | 1.3511333E-04 | -1.42227E-05 | 9.2033531E-08 | 5.9200809E-08 | 3.0971072E-09 |
| 7 | 0 | -2.1892949E-04 | -2.4673796E-04 | 4.7754473E-05 | -1.0776574E-06 | -6.8294433E-07 | 8.7686793E-09 | 8.4031379E-09 |
| 11 | 0 | -8.2983816E-06 | -1.0903663E-04 | 3.9947552E-05 | -8.981958E-06 | -1.9084984E-06 | 9.1885918E-07 | -1.0129499E-07 |
| 12 | 0 | -9.7334742E-07 | 3.8530133E-05 | -5.7115607E-05 | 2.7528873E-05 | -5.8665589E-06 | 2.6958767E-07 | -6.6758591E-09 |
| 16 | 0 | -2.2884532E-04 | 1.901354E-04 | -3.5479825E-05 | 2.0361279E-06 | 6.3751523E-07 | 4.9107752E-08 | -7.6046835E-09 |
| 17 | 0 | -4.6886096E-05 | 1.1644194E-04 | -1.5775715E-05 | 9.6107425E-07 | 4.5308513E-08 | 2.4602042E-08 | 5.9680459E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -1.3923193E-10 | -3.3623728E-11 | -3.2954555E-12 | -1.1080966E-13 | 6.0145658E-15 | 1.7701054E-15 | 2.4843809E-16 |
| 7 | 6.6038494E-10 | -2.5255928E-11 | -1.1712202E-11 | -1.3946328E-12 | -3.9487643E-14 | 9.6566158E-15 | 2.1111601E-15 |
| 11 | 3.1103377E-09 | -8.8263964E-10 | 1.7287195E-11 | 2.8125655E-11 | 2.3977508E-12 | -6.1312525E-13 | -1.0719878E-13 |
| 12 | 1.982707E-08 | -3.3128209E-10 | -5.0460072E-10 | -7.4128698E-11 | 6.9448678E-12 | 6.0097044E-12 | -8.075815E-13 |
| 16 | -2.9051179E-09 | -4.2111471E-10 | -1.3360337E-11 | 9.9190349E-12 | 3.1655886E-12 | 5.2049778E-13 | 3.4342588E-14 |
| 17 | 7.4130689E-10 | -2.1682215E-11 | -3.5845458E-11 | -1.0038829E-11 | -1.7245978E-12 | -1.3337483E-13 | 2.8221441E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | 4.2166955E-19 | 4.2308906E-18 | 2.3888337E-19 | -7.5272974E-20 |
| 7 | 1.7484288E-16 | -3.8321743E-18 | -2.2140997E-18 | -3.7026635E-20 |
| 11 | -1.2066232E-14 | 2.6442409E-15 | 1.1281265E-15 | -1.2731435E-16 |
| 12 | -1.6327537E-14 | -3.9861242E-16 | 1.4322616E-15 | -8.6222508E-17 |
| 16 | -9.5279779E-15 | -4.2244087E-15 | -6.6044624E-16 | 1.3773764E-16 |
| 17 | 1.5516333E-14 | 3.6045923E-15 | 2.8661253E-16 | -1.6924525E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 27.99 | mm | 0.112 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 48.59 | mm | 0.194 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

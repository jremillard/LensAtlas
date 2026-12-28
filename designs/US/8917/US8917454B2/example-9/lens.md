# Zoom lens, 5 elements, 7.05 to 19.94 mm, f/4 to 6.21

- lens: US8917454B2/example-9
- source: US8917454B2
- example: Example 9, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.05 to 19.94
- f_number: 4 to 6.21
- half_field_deg: 32.57 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 5
elements and 8 aspheric surfaces. The focal length is 7.05 to 19.94 mm at f/4 to 6.21, with a half
field of 32.57 to 11.65 degrees. The table gives 2 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 7.05 | 4 | 32.57 | 19.91 | 9.04 |
| 2 | 19.94 | 6.21 | 11.655 | 2.06 | 20.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 302.0502 | 1.7 | 1.53389 / 56 | element 1, asphere |
| 2 | 5.6 | 2.52 | air | asphere |
| 3 | 9.7968 | 1.8 | 1.63355 / 23.6 | element 2 |
| 4 | 14.5928 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 7.2538 | 2.8 | 1.53389 / 56 | element 3, asphere |
| 7 | -7.7898 | 0.15 | air |  |
| 8 | -17.4785 | 1.04 | 1.58364 / 30.3 | element 4, asphere |
| 9 | 8.2962 | 2.07 | air | asphere |
| 10 | -18.9287 | 1.39 | 1.53389 / 56 | element 5, asphere |
| 11 | -7.7084 | d11 | air | asphere |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 5.27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.5665234 | 2.4192415E-03 | -4.4731871E-04 | 1.7496179E-04 | 3.4792988E-05 | -1.8101342E-05 | -1.6667021E-06 | 7.7816384E-07 |
| 2 | -0.5318686 | 2.378481E-03 | 9.4379455E-04 | -5.3494218E-04 | 3.9776977E-04 | -7.9143834E-05 | -2.4294891E-06 | 7.2836849E-07 |
| 4 | -1.2005371 | -6.3007061E-05 | -6.1059397E-04 | 3.0623013E-04 | -1.2494153E-04 | 8.6428763E-06 | 3.930585E-06 | -2.8048845E-07 |
| 6 | -6.6120555 | -1.0376105E-03 | 3.304949E-03 | -1.4553319E-03 | 2.7405038E-04 | 3.1968874E-05 | -8.1301284E-06 | -1.0193861E-05 |
| 8 | 3.0218954 | 3.002732E-03 | -2.1664072E-03 | 1.2801072E-03 | -4.2011643E-04 | -1.2891568E-04 | 1.8872516E-05 | 3.9276745E-05 |
| 9 | -2.0955427 | 2.9841267E-03 | 6.4405911E-04 | 1.9239372E-04 | -4.9887499E-04 | -4.1843075E-05 | 2.9754706E-05 | 1.9428754E-05 |
| 10 | -1.7535765 | 1.7909313E-03 | 1.1806457E-04 | -1.5662827E-04 | -2.6491528E-05 | -2.8602475E-05 | -1.3386085E-05 | -6.4350812E-07 |
| 11 | -2.7736191 | 1.1495982E-03 | -1.1042296E-03 | 1.0041498E-04 | -1.4063624E-05 | -2.551394E-05 | -4.8680042E-06 | 2.546513E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 2.2474458E-08 | -1.8269282E-08 | 1.1719551E-09 |
| 2 | 7.6172436E-08 | 2.0119815E-08 | -4.1627089E-09 |
| 4 | -4.7799602E-08 | -1.0355952E-08 | 2.1349858E-09 |
| 6 | 2.3546195E-06 | 0 | 0 |
| 8 | -8.5500394E-06 | 0 | 0 |
| 9 | -2.4287579E-06 | 0 | 0 |
| 10 | 5.3285179E-06 | 0 | 0 |
| 11 | 1.4034663E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.05 | mm | 0.0282 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 19.94 | mm | 0.0798 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.

# Wide-angle lens, 6 elements, 3.03 mm, f/2.2

- lens: US9239447B1/embodiment-3
- source: US9239447B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.03
- f_number: 2.2
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.03 mm at f/2.2, with a half field of 45 degrees.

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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.088 | air | stop |
| 2 | 1.848 | 0.391 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.428 | 0.221 | air | asphere |
| 4 | -14.489 | 0.47 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.171 | 0.291 | air | asphere |
| 6 | -0.939 | 0.22 | 1.65 / 21.5 | element 3, asphere |
| 7 | -1.321 | 0.05 | air | asphere |
| 8 | -1.583 | 0.25 | 1.65 / 21.5 | element 4, asphere |
| 9 | -2.743 | 0.05 | air | asphere |
| 10 | 3.8 | 0.562 | 1.544 / 55.9 | element 5, asphere |
| 11 | 98.478 | 0.05 | air | asphere |
| 12 | 1.055 | 0.572 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.994 | 0.8 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.51837 | -4.9615E-02 | -3.5021E-02 | -2.5732E-01 | 6.1875E-01 | -1.1174E+00 | 3.8876E-01 | 6.446E-11 |
| 3 | 74.377 | -1.222E-01 | -2.0567E-01 | -5.5104E-03 | -2.3219E-01 | -7.3509E-02 | 1.339E-01 | 1.166E-09 |
| 4 | -73.515 | -1.6209E-01 | -1.6268E-01 | -1.7165E-01 | -2.1658E-01 | 2.7932E-01 | 9.3622E-02 | -1.9379E-09 |
| 5 | 2.4941 | -1.4057E-01 | -1.3161E-01 | 9.9381E-02 | -9.155E-02 | 2.0787E-01 | -1.2188E-01 | -6.0509E-02 |
| 6 | -1.1529 | -3.6734E-01 | 1.1861E+00 | -3.6565E+00 | 8.5966E+00 | -1.1505E+01 | 7.7484E+00 | -2.0293E+00 |
| 7 | -2.7527 | 5.0239E-02 | -2.1587E-01 | 5.668E-01 | -6.3316E-01 | 3.1138E-01 | -8.2249E-02 | 2.5151E-02 |
| 8 | -16.507 | 8.4661E-03 | 3.3039E-02 | -5.415E-02 | 1.3013E-02 | 5.4106E-04 | -3.0549E-04 | -1.6461E-03 |
| 9 | -34.968 | -1.4758E-01 | 1.6223E-01 | -1.5046E-01 | 1.2644E-01 | -6.1084E-02 | 1.1363E-02 | 7.5347E-05 |
| 10 | -1.4396 | 2.2742E-01 | -4.3838E-01 | 4.6676E-01 | -3.5699E-01 | 1.6968E-01 | -4.4437E-02 | 4.8103E-03 |
| 11 | -99 | 2.3175E-01 | -1.6887E-01 | 4.929E-02 | -3.2356E-03 | -1.5908E-03 | 3.5694E-04 | -2.2214E-05 |
| 12 | -1.3755 | -2.4282E-01 | 5.215E-02 | 1.3316E-02 | -8.5351E-03 | 1.6827E-03 | -1.5155E-04 | 5.2762E-06 |
| 13 | -1.5931 | -2.1656E-01 | 9.086E-02 | -2.6708E-02 | 5.1404E-03 | -5.879E-04 | 3.634E-05 | -9.6072E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03 | mm | 0.0121 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.41 | mm | 0.0353 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.63 | mm | 0.037 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.47 | mm | 0.0518 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.29 | mm | 0.0503 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.25 | mm | 0.058 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.18 | mm | 0.113 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

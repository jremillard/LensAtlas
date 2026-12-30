# Wide-angle lens, 5 elements, f/1.2

- lens: US10996439B2/embodiment-3
- source: US10996439B2
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.99
- f_number: 1.2
- half_field_deg: 51.31
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly". It has
5 elements and 10 aspheric surfaces. The patent prints no focal length; the table gives 1.971 mm,
with a half field of 51.31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.0712 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.4658 | 2.3442 | 1.53 / 55.8 | element 1, asphere |
| 2 | -3.3541 | 0.3797 | air | asphere |
| 3 | 3.8379 | 0.5462 | 1.62 / 23.5 | element 2, asphere |
| 4 | 1.7122 | 1.6195 | air | asphere |
| 5 | 11.4503 | 1.3724 | 1.53 / 55.8 | element 3, asphere |
| 6 | -4.3354 | 0.03 | air | asphere |
| 7 | 3.187 | 1.9324 | 1.53 / 55.8 | element 4, asphere |
| 8 | -5.353 | 0.4478 | air | asphere |
| 9 | 2.6936 | 1.0386 | 1.62 / 23.5 | element 5, asphere |
| 10 | 2.1958 | 0.7756 | air | asphere |
| 11 | infinity | 0.21 | 1.51 / 64.2 |  |
| 12 | infinity | 0.0549 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.7891 | 3.9878E-03 | -2.2125E-04 | 9.1487E-06 | -2.4679E-07 | 4.1969E-09 | -3.947E-11 | 1.5242E-13 |
| 2 | -21.21 | 9.1988E-03 | -1.2003E-03 | 1.0237E-04 | -5.37E-06 | 1.6807E-07 | -2.9078E-09 | 2.1521E-11 |
| 3 | 1.1923 | 5.4197E-03 | -9.4525E-03 | 3.9457E-03 | -1.065E-03 | 1.5893E-04 | -1.3346E-05 | 4.678E-07 |
| 4 | -0.1651 | -4.8952E-02 | 7.3165E-02 | -7.0543E-02 | 5.1403E-02 | -2.097E-02 | 4.8084E-03 | -4.5752E-04 |
| 5 | -3.9023 | 4.086E-03 | -5.4065E-03 | 2.2594E-03 | -6.3322E-04 | 1.0293E-04 | -9.0134E-06 | 3.0913E-07 |
| 6 | 2.6267 | -2.0377E-02 | 9.6595E-04 | 9.9352E-04 | -6.9453E-04 | 2.011E-04 | -2.6801E-05 | 1.4101E-06 |
| 7 | -3.4794 | -3.2453E-03 | 2.6154E-03 | -7.5611E-04 | 9.8857E-05 | -1.0732E-05 | 3.4432E-07 | -5.9364E-09 |
| 8 | -12.014 | -1.1613E-02 | 6.9425E-03 | -1.6759E-03 | 1.4598E-04 | -7.3967E-06 | 3.3301E-07 | -4.6936E-09 |
| 9 | -1.8745 | -4.0872E-02 | 1.1774E-03 | -4.5816E-04 | 1.3441E-04 | -1.4359E-05 | 5.7535E-07 | -9.2178E-09 |
| 10 | -3.5188 | -5.1639E-03 | -6.7735E-03 | 1.5011E-03 | -1.8255E-04 | 1.265E-05 | -4.8401E-07 | 7.5549E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.0549 | mm | 0.039 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 1.99 | mm | 0.0243 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.0 %
  short (1.971 instead of 1.99 mm).
- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.971 mm follows from the table.

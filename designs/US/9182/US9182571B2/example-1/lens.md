# Wide-angle lens, 5 elements, 0.768 mm, f/2.01

- lens: US9182571B2/example-1
- source: US9182571B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.768
- f_number: 2.01
- half_field_deg: 97.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM CORPORATION from the patent "Wide-angle imaging lens and imaging
apparatus". It has 5 elements and 7 aspheric surfaces. The focal length is 0.768 mm at f/2.01, with
a half field of 97.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 97.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.36967 | 1.499 | 1.7725 / 49.6 | element 1 |
| 2 | 2.84516 | 1.301 | air |  |
| 3 | 6.34943 | 0.645 | 1.53391 / 55.89 | element 2, asphere |
| 4 | 0.86764 | 1.741 | air | asphere |
| 5 | 4.9303 | 1.764 | 1.63366 / 23.81 | element 3, asphere |
| 6 | -2.65066 | 0.195 | air | asphere |
| 7 | infinity | 0.273 | air | stop |
| 8 | 5.77736 | 0.539 | 1.63366 / 23.81 | element 4, asphere |
| 9 | 1.1115 | 1.63 | 1.53391 / 55.89 | element 5, asphere |
| 10 | -1.5008 | 1.3117 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.512 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.1133239E-01 | -1.925234E-01 | 2.0642467E-01 | 7.6981207E-02 | -2.3595131E-01 | -8.030718E-03 | 1.5297031E-01 |
| 4 | -1 | -4.7955572E-01 | 1.818535E+00 | -1.3976476E-01 | -8.9435835E+00 | 1.2347456E+01 | 1.1448004E+01 | -3.1648347E+01 |
| 5 | -1 | 3.7230898E-02 | -1.3358061E-01 | 1.4986955E-01 | 4.0319225E-01 | -7.4777341E-01 | -8.9656E-01 | 2.4257764E+00 |
| 6 | -1 | -6.0192843E-02 | 2.3543398E-01 | 4.1194537E-01 | -1.5415033E+00 | -2.2747227E+00 | 9.3899253E+00 | 3.9693746E+00 |
| 8 | -1 | -6.8994385E-03 | 2.1456455E-01 | -1.053968E+00 | 1.6016356E+00 | 1.4198036E+01 | -4.2840602E+01 | -5.005029E+01 |
| 9 | -1 | 3.0238434E-01 | -8.706028E-01 | 3.6311181E-01 | 1.4951563E+01 | -3.1667615E+01 | -3.8311614E+01 | 1.598436E+02 |
| 10 | -1 | 1.8738006E-01 | -6.9579789E-01 | 4.011867E-01 | 4.6697714E+00 | -9.365661E+00 | -9.7339793E+00 | 3.6878004E+01 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -2.2123073E-02 | -5.6390468E-02 | 1.3663057E-02 | 1.2231006E-02 | -3.7027998E-03 | -1.5317624E-03 | 5.237856E-04 |
| 4 | -2.1030359E+00 | 3.9329336E+01 | -9.9224058E+00 | -2.76151E+01 | 1.1514445E+01 | 1.1195828E+01 | -5.7842627E+00 |
| 5 | 5.4055287E-01 | -4.0231623E+00 | 1.0847869E+00 | 3.3278282E+00 | -1.7796933E+00 | -1.7158127E+00 | 1.6135725E+00 |
| 6 | -2.7506591E+01 | -2.6824127E+00 | 4.6403409E+01 | 1.8604539E+00 | -4.8052319E+01 | -8.6067673E+00 | 3.5078398E+01 |
| 8 | 2.8358264E+02 | -6.1842225E+01 | -7.8219479E+02 | 6.6178925E+02 | 9.0851711E+02 | -1.2834142E+03 | -2.3540901E+02 |
| 9 | -1.7101043E+01 | -3.5619365E+02 | 2.4959638E+02 | 3.656558E+02 | -4.489465E+02 | -1.1577502E+02 | 3.3382956E+02 |
| 10 | 2.9908827E+00 | -7.168209E+01 | 2.1547035E+01 | 7.7249941E+01 | -3.7884641E+01 | -4.878527E+01 | 2.996479E+01 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.0493455E-04 | -3.8856389E-05 | -2.9252174E-06 | 1.1607213E-06 |
| 4 | -2.4451572E+00 | 1.4253445E+00 | 2.2276164E-01 | -1.4035564E-01 |
| 5 | 1.213125E-01 | -6.1229519E-01 | 2.6732451E-01 | -3.9200097E-02 |
| 6 | 1.0616062E+01 | -1.7153585E+01 | -4.8561604E+00 | 4.8157558E+00 |
| 8 | 8.962126E+02 | -2.0388022E+02 | -1.52963E+02 | 4.7346028E+01 |
| 9 | -6.6131683E+01 | -8.8089448E+01 | 4.254752E+01 | -3.8361631E+00 |
| 10 | 1.6076027E+01 | -1.1214182E+01 | -2.2772033E+00 | 1.7089802E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.768 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.512 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.

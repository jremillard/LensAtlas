# Miniature camera lens, 6 elements, 4.39 mm, f/2.19

- lens: US9739978B2/example-2
- source: US9739978B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.39
- f_number: 2.19
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.39 mm at f/2.19, with a half field of 38.3 degrees.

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
| 1 | infinity | -0.14946 | air | stop |
| 2 | 1.8949 | 0.64597 | 1.54488 / 54.867 | element 1, asphere |
| 3 | -57.13044 | 0.08601 | air | asphere |
| 4 | 5.24273 | 0.21751 | 1.6335 / 21.3 | element 2, asphere |
| 5 | 2.10809 | 0.51182 | air | asphere |
| 6 | 9.37174 | 0.40499 | 1.54488 / 54.867 | element 3, asphere |
| 7 | 22.19569 | 0.58865 | air | asphere |
| 8 | -8.87784 | 0.48596 | 1.54488 / 54.867 | element 4, asphere |
| 9 | -1.515 | 0.09558 | air | asphere |
| 10 | -3.90057 | 0.25393 | 1.6335 / 24.5 | element 5, asphere |
| 11 | -3.80807 | 0.30206 | air | asphere |
| 12 | -168.1754 | 0.39461 | 1.54488 / 54.867 | element 6, asphere |
| 13 | 1.40186 | 0.47831 | air | asphere |
| 14 | infinity | 0.25111 | 1.51633 / 64.141 |  |
| 15 | infinity | 0.48548 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0597458 | -2.0578464E-02 | -3.872921E-01 | 4.0501638E+00 | -1.7002169E+01 | 3.8313719E+01 | -4.850503E+01 | 2.9856908E+01 |
| 3 | -782.79743 | -1.4812662E-01 | 1.999542E-01 | -3.3847E-01 | 1.4339857E+00 | -2.1241648E+00 | -2.4381804E+00 | 1.3070545E+01 |
| 4 | -50.636467 | -1.982699E-01 | -1.6407815E-01 | 1.9045117E+00 | -4.1723969E+00 | 5.6552864E+00 | -3.8156472E+00 | -3.4205051E+00 |
| 5 | -8.3497047 | -7.7190262E-02 | -9.2988261E-02 | 1.3994223E+00 | -3.3171274E+00 | 1.7360708E+00 | 1.2934747E+01 | -4.1618081E+01 |
| 6 | 35.544385 | -2.0051112E-01 | 4.531152E-01 | -1.4485601E+00 | 2.9827537E+00 | -4.6153062E+00 | 5.377799E+00 | -3.3542165E+00 |
| 7 | -17.861924 | -1.5099467E-01 | 8.0940408E-01 | -4.1041845E+00 | 8.4413349E+00 | -1.0204407E+00 | -3.1703834E+01 | 7.2936934E+01 |
| 8 | 13.037521 | -9.7225235E-02 | 1.3699451E+00 | -6.3834316E+00 | 1.5747714E+01 | -2.2267214E+01 | 1.6680111E+01 | -2.745133E+00 |
| 9 | -0.57039308 | -6.1902621E-02 | 8.5442947E-01 | -2.4348584E+00 | 4.3779019E+00 | -5.0759714E+00 | 3.4146255E+00 | -7.8543074E-01 |
| 10 | -3.9393358 | -4.4842935E-02 | 2.1722061E-01 | -3.3455355E-01 | 4.4158702E-01 | -8.6130268E-01 | 1.2263245E+00 | -1.0155751E+00 |
| 11 | -0.937709439 | 8.5181656E-02 | -5.4095567E-02 | 3.6979936E-02 | -1.0233445E-01 | -1.4030541E-03 | 1.7298428E-01 | -1.798988E-01 |
| 12 | -5.939211 | -1.5867926E-01 | 1.1929943E-01 | -1.4922541E-01 | 2.1602752E-01 | -1.7966536E-01 | 7.6600436E-02 | -4.6657258E-03 |
| 13 | -6.1388526 | -1.6307553E-01 | 1.6345332E-01 | -1.5279856E-01 | 1.8096131E-01 | -1.5708172E-01 | 7.7755035E-02 | -1.6572247E-02 |

| surface | A11 | A12 | A13 | A14 |
|---|---|---|---|---|
| 2 | 7.5843899E-01 | -1.3294032E+01 | 7.6312717E+00 | -1.431401E+00 |
| 3 | -2.092676E+01 | 1.7546786E+01 | -7.7517603E+00 | 1.4260495E+00 |
| 4 | 1.0843833E+01 | -1.0861891E+01 | 5.2366512E+00 | -1.0205064E+00 |
| 5 | 6.0805289E+01 | -4.9009876E+01 | 2.1097811E+01 | -3.8006109E+00 |
| 6 | -1.3469471E+00 | 4.3660898E+00 | -3.1556928E+00 | 8.1168295E-01 |
| 7 | -8.2974615E+01 | 5.3893168E+01 | -1.9150652E+01 | 2.9065436E+00 |
| 8 | -6.094016E+00 | 5.4912048E+00 | -1.9691209E+00 | 2.7153074E-01 |
| 9 | -5.6774901E-01 | 4.9735205E-01 | -1.4816678E-01 | 1.617988E-02 |
| 10 | 4.9735456E-01 | -1.4373562E-01 | 2.2782568E-02 | -1.5324661E-03 |
| 11 | 8.7164557E-02 | -2.3232539E-02 | 3.3272981E-03 | -2.0236088E-04 |
| 12 | -1.0940218E-02 | 5.046608E-03 | -9.3459294E-04 | 6.5313765E-05 |
| 13 | -2.3693009E-03 | 2.1850737E-03 | -4.6498347E-04 | 3.4704303E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.39 | mm | 0.0176 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.13 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

# Miniature camera lens, 5 elements, 6.38 mm, f/2.4

- lens: US12124005B2/example-5
- source: US12124005B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.38
- f_number: 2.4
- half_field_deg: 19.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 6.38 mm at f/2.4, with a half field of 19.5
degrees.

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
- Half field: 19.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7666 | air | stop |
| 2 | 1.4056 | 1.0133 | 1.544 / 56.44 | element 1, asphere |
| 3 | 14.3508 | 0.139 | air | asphere |
| 4 | 3.6592 | 0.205 | 1.671 / 19.24 | element 2, asphere |
| 5 | 1.6865 | 0.2998 | air | asphere |
| 6 | 5.0353 | 0.222 | 1.535 / 55.69 | element 3, asphere |
| 7 | 2.683 | 1.5863 | air | asphere |
| 8 | -3.77 | 0.25 | 1.544 / 56.44 | element 4, asphere |
| 9 | 15.7578 | 0.08 | air | asphere |
| 10 | -9.1695 | 0.6446 | 1.671 / 19.24 | element 5, asphere |
| 11 | -4.428 | 0.2833 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.4182 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1108557 | -1.712619E-01 | 8.890021E-01 | -2.646074E+00 | 4.786277E+00 | -5.479756E+00 | 3.993536E+00 | -1.799029E+00 |
| 3 | 0 | -1.288577E-01 | 6.424998E-01 | -1.742375E+00 | 3.066162E+00 | -3.577621E+00 | 2.75311E+00 | -1.340332E+00 |
| 4 | 7.11571 | -5.089155E-01 | 3.222356E+00 | -1.322832E+01 | 3.602922E+01 | -6.455097E+01 | 7.528132E+01 | -5.487783E+01 |
| 5 | 2.633192 | -1.257175E+00 | 1.449388E+01 | -1.030947E+02 | 4.622265E+02 | -1.328616E+03 | 2.447942E+03 | -2.794155E+03 |
| 6 | 19.97491 | 3.28861E-01 | -2.864228E+00 | 1.828733E+01 | -6.572087E+01 | 1.345571E+02 | -1.356144E+02 | 1.697635E+01 |
| 7 | 0.6187389 | 3.667186E-01 | -4.684671E+00 | 4.962435E+01 | -3.038115E+02 | 1.142452E+03 | -2.676384E+03 | 3.80942E+03 |
| 8 | 4.478431 | -1.359776E-01 | -4.762846E-02 | 1.872984E-01 | 8.653392E-02 | -9.141336E-01 | 1.46781E+00 | -1.112846E+00 |
| 9 | 25 | -6.95285E-02 | -2.189334E-01 | 5.797964E-01 | -8.460341E-01 | 7.902927E-01 | -4.764257E-01 | 1.77733E-01 |
| 10 | -10.01709 | 1.989956E-04 | -3.351401E-02 | 6.414583E-03 | 4.67596E-02 | -5.644268E-02 | 3.086132E-02 | -9.054955E-03 |
| 11 | -5.514674 | -7.147303E-02 | 7.449266E-02 | -7.702855E-02 | 5.399485E-02 | -2.250085E-02 | 4.949107E-03 | -2.99196E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 4.574331E-01 | -5.031718E-02 |
| 3 | 3.725781E-01 | -4.495127E-02 |
| 4 | 2.264992E+01 | -4.035672E+00 |
| 5 | 1.800003E+03 | -5.006229E+02 |
| 6 | 8.26818E+01 | -4.991911E+01 |
| 7 | -3.015192E+03 | 1.018761E+03 |
| 8 | 4.153988E-01 | -6.086244E-02 |
| 9 | -3.721955E-02 | 3.341579E-03 |
| 10 | 1.376893E-03 | -8.528713E-05 |
| 11 | -7.440632E-05 | 1.032679E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.38 | mm | 0.0255 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.5 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

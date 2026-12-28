# Infrared lens, 5 elements, 0.8 mm, f/1.27

- lens: US12429670B2/embodiment-8
- source: US12429670B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.8
- f_number: 1.27
- half_field_deg: 70.6
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 0.8 mm
at f/1.27, with a half field of 70.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.2107 | 0.35 | 1.535 / 56 | element 1, asphere |
| 2 | -9.901 | 0.867 | air | asphere |
| 3 | infinity | 0.088 | air | stop |
| 4 | -4.4558 | 0.655 | 1.826 / 32.3 | element 2, asphere |
| 5 | -6.8114 | 0.053 | air | asphere |
| 6 | infinity | 0.05 | air |  |
| 7 | 1.5308 | 0.489 | 1.634 / 20.4 | element 3, asphere |
| 8 | -2.393 | 0.182 | air | asphere |
| 9 | -0.6744 | 0.802 | 1.535 / 56 | element 4, asphere |
| 10 | -1.0157 | 0.07 | air | asphere |
| 11 | 1.5174 | 1.156 | 1.616 / 23.5 | element 5, asphere |
| 12 | -6.5482 | 0.332 | air | asphere |
| 13 | infinity | 0.21 | 1.508 / 64.2 |  |
| 14 | infinity | 0.277 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -14.8953 | 3.8234958E-01 | -4.6965601E-01 | 4.2827755E-01 | -2.7859556E-01 | 1.2560666E-01 | -3.8278121E-02 | 7.5106754E-03 |
| 2 | -82.8311 | 1.2001101E+00 | -2.3708439E+00 | 4.4427198E+00 | -7.1670986E+00 | 9.3606506E+00 | -9.2165478E+00 | 6.0704166E+00 |
| 4 | -15.2726 | -2.4045062E-01 | 1.9270134E+00 | -3.3714616E+01 | 3.422594E+02 | -2.0757037E+03 | 7.415419E+03 | -1.4495389E+04 |
| 5 | -66.8038 | -6.6378888E-01 | 1.101842E+00 | -3.0608246E+00 | 1.1346914E+01 | -2.7094961E+01 | 3.7779981E+01 | -2.9093967E+01 |
| 7 | 0.0339741 | -6.0251304E-01 | 1.3911157E+00 | -8.091402E+00 | 2.411635E+01 | -3.8785623E+01 | 3.6979431E+01 | -2.1075376E+01 |
| 8 | -87.621 | -1.575562E-01 | 4.297267E+00 | -1.8311284E+01 | 4.2002914E+01 | -6.2337245E+01 | 6.2433906E+01 | -4.2089634E+01 |
| 9 | -1.00767 | 1.2887899E+00 | -2.9726331E-01 | 2.3466357E-01 | -6.9326711E+00 | 1.962367E+01 | -2.7109363E+01 | 2.1897437E+01 |
| 10 | -0.975116 | 4.1220641E-01 | -1.0390821E+00 | 2.9031659E+00 | -5.9963472E+00 | 8.2710997E+00 | -7.2540441E+00 | 3.9465537E+00 |
| 11 | -0.198182 | 1.2226786E-01 | -9.1513157E-01 | 2.3199625E+00 | -3.8638675E+00 | 4.3139079E+00 | -3.2808479E+00 | 1.7030262E+00 |
| 12 | -4.93623 | -1.5584261E-01 | 3.1477301E-01 | -2.8562693E-01 | -6.5308964E-02 | 4.5020426E-01 | -5.2914135E-01 | 3.4262613E-01 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 1 | -8.5442881E-04 | 4.273245E-05 | 0 | 0 |
| 2 | -2.3011999E+00 | 3.7478255E-01 | 0 | 0 |
| 4 | 1.2073638E+04 | 0 | 0 | 0 |
| 5 | 9.7336478E+00 | 0 | 0 | 0 |
| 7 | 6.6522267E+00 | -8.9494731E-01 | 0 | 0 |
| 8 | 1.8463781E+01 | -4.8046415E+00 | 5.6607644E-01 | 0 |
| 9 | -1.0551026E+01 | 2.8201125E+00 | -3.2295401E-01 | 0 |
| 10 | -1.2805212E+00 | 2.2510675E-01 | -1.6326803E-02 | 0 |
| 11 | -5.9285949E-01 | 1.3201459E-01 | -1.6920896E-02 | 9.4324952E-04 |
| 12 | -1.3709374E-01 | 3.3722686E-02 | -4.6765541E-03 | 2.7958987E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.61 | mm | 0.0209 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.84 | mm | 0.143 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.75 | mm | 0.166 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.12 | mm | 0.017 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.

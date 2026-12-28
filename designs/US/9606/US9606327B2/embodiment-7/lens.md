# Wide-angle lens, 6 elements, 1.12 mm, f/2.85

- lens: US9606327B2/embodiment-7
- source: US9606327B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.12
- f_number: 2.85
- half_field_deg: 70.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, image capturing unit
and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is 1.12 mm at
f/2.85, with a half field of 70.8 degrees.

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
- Half field: 70.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.615 | 0.8 | 1.544 / 55.9 | element 1, asphere |
| 2 | 0.817 | 1.701 | air | asphere |
| 3 | 6.513 | 0.976 | 1.639 / 23.5 | element 2, asphere |
| 4 | -3.732 | 0.181 | air | asphere |
| 5 | 4.885 | 0.414 | 1.544 / 55.9 | element 3, asphere |
| 6 | -9.93 | 0.064 | air | asphere |
| 7 | infinity | 0.091 | air | stop |
| 8 | -910.21 | 0.692 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.693 | 0.05 | air | asphere |
| 10 | -0.731 | 0.3 | 1.639 / 23.5 | element 5, asphere |
| 11 | -7.259 | 0.2 | air | asphere |
| 12 | 1.61 | 0.688 | 1.544 / 55.9 | element 6, asphere |
| 13 | 14.124 | 0.2 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.568 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -12.497 | -1.5743E-03 | 7.0097E-05 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.5308 | 1.1653E-01 | -2.3029E-02 | 1.0164E-03 | 0 | 0 | 0 | 0 |
| 3 | -99 | -3.7305E-03 | -8.2538E-03 | 5.5964E-03 | -1.6835E-03 | 0 | 0 | 0 |
| 4 | -46.436 | -3.4455E-03 | 3.1833E-03 | -5.2244E-03 | 0 | 0 | 0 | 0 |
| 5 | 2.384 | 1.1228E-01 | -2.2848E-01 | 1.2155E-01 | 0 | 0 | 0 | 0 |
| 6 | -99 | 7.1245E-03 | -2.7917E-01 | 5.5012E-01 | 0 | 0 | 0 | 0 |
| 8 | -48.378 | -9.5593E-02 | 5.3875E-01 | -5.4335E+00 | 3.3719E+00 | 0 | 0 | 0 |
| 9 | -1.4886 | 3.042E-01 | -4.2475E+00 | 1.0014E+01 | -1.1406E+01 | 0 | 0 | 0 |
| 10 | -5.8094 | -9.2912E-01 | 2.5855E+00 | -2.3637E+01 | 1.2839E+02 | -3.8805E+02 | 6.1104E+02 | -3.9454E+02 |
| 11 | -1 | -9.4608E-02 | -1.4802E-01 | 1.834E+00 | -4.2559E+00 | 5.0183E+00 | -3.0487E+00 | 7.3584E-01 |
| 12 | -1.7344 | -3.124E-01 | 3.4287E-01 | -3.3751E-01 | 2.514E-01 | -1.1648E-01 | 2.8936E-02 | -2.9648E-03 |
| 13 | -99 | 9.3959E-02 | -2.0282E-01 | 1.8442E-01 | -1.0971E-01 | 4.1245E-02 | -8.6241E-03 | 7.3432E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.12 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.87 | mm | 0.015 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.86 | mm | 0.0309 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.08 | mm | 0.0486 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.29 | mm | 0.0103 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.28 | mm | 0.0262 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

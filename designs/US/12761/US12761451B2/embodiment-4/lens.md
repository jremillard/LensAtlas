# Wide-angle lens, 6 elements, 1.52 mm, f/2.4

- lens: US12761451B2/embodiment-4
- source: US12761451B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.52
- f_number: 2.4
- half_field_deg: 59.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.52 mm at f/2.4, with a half field of 59.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.364 | 0.634 | 1.511 / 56.8 | element 1, asphere |
| 2 | 0.8941 | 1.081 | air | asphere |
| 3 | infinity | -0.065 | air |  |
| 4 | 2.5034 | 1.1 | 1.669 / 19.5 | element 2, asphere |
| 5 | 1.6552 | 0.16 | air | asphere |
| 6 | infinity | -0.039 | air | stop |
| 7 | 1.7424 | 1.041 | 1.566 / 37.4 | element 3, asphere |
| 8 | -42.9294 | 0.108 | air | asphere |
| 9 | infinity | 0.021 | air |  |
| 10 | 1.9382 | 0.928 | 1.544 / 56 | element 4, asphere |
| 11 | -2.0881 | 0.2 | air | asphere |
| 12 | -0.6991 | 0.342 | 1.669 / 19.5 | element 5, asphere |
| 13 | -1.2231 | 0.032 | air | asphere |
| 14 | 1.0242 | 0.633 | 1.544 / 56 | element 6, asphere |
| 15 | 1.9537 | 0.6 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 0.3 | 1.517 / 64.2 |  |
| 19 | infinity | 0.154 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.17613 | 1.0828331E-03 | -2.5985011E-03 | 5.8072343E-04 | -3.724481E-05 | 0 | 0 | 0 |
| 2 | -0.739 | -2.980722E-02 | 4.1776675E-02 | -6.7800789E-02 | 3.5198914E-02 | -7.1480415E-03 | 0 | 0 |
| 4 | -4.43659 | 3.8194725E-02 | -4.7971325E-03 | 1.9890047E-03 | -7.2346582E-03 | 3.8511879E-03 | 0 | 0 |
| 5 | -7.95924 | 3.504539E-01 | -1.5425342E-01 | 9.8380728E-01 | -4.5854001E+00 | 1.105272E+01 | 0 | 0 |
| 7 | -9.45457 | 2.3767013E-01 | 1.444464E+00 | -2.1495695E+01 | 1.449995E+02 | -4.7024582E+02 | 5.917082E+02 | 0 |
| 8 | -90 | -5.411582E-01 | 1.6503275E+00 | -4.4138083E+00 | 8.0172618E+00 | -8.4497332E+00 | 4.1166887E+00 | 0 |
| 10 | -25.4798 | -1.3934415E-01 | 3.3780186E-01 | -5.8397649E-01 | 6.7286727E-01 | -4.746131E-01 | 1.4036045E-01 | 0 |
| 11 | -0.732794 | -3.5065871E-01 | 6.7278508E-01 | -5.5258319E-01 | -6.0471858E-01 | 1.5603859E+00 | -1.1623445E+00 | 2.9970011E-01 |
| 12 | -0.818725 | 8.5352246E-01 | -9.2636119E-01 | 7.7032299E-01 | -9.6343233E-01 | 9.991465E-01 | -5.3880023E-01 | 1.1357969E-01 |
| 13 | -0.698678 | 5.3024066E-01 | -4.8249965E-01 | 2.4060815E-01 | -6.0725674E-02 | 2.891187E-03 | 4.5641923E-03 | -1.2296154E-03 |
| 14 | -1.19096 | -2.2533294E-01 | 1.3887058E-01 | -7.426286E-02 | 2.3019106E-02 | -3.9174279E-03 | 3.5172709E-04 | -1.3364579E-05 |
| 15 | -4.43065 | 1.2096206E-02 | -1.5717014E-02 | -9.788764E-04 | 2.0844606E-03 | -5.6062397E-04 | 6.3735179E-05 | -2.6891835E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.52 | mm | 0.00608 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.61 | mm | 0.0209 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.21 | mm | 0.122 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.98 | mm | 0.0238 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.01 | mm | 0.0161 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.19 | mm | 0.0255 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

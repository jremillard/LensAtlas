# Wide-angle lens, 7 elements, 1.4 mm, f/1.98

- lens: US10656380B2/embodiment-6
- source: US10656380B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.4
- f_number: 1.98
- half_field_deg: 60.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 1.4 mm at f/1.98, with a half field of 60.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.518 | 0.327 | 1.669 / 19.5 | element 1, asphere |
| 2 | -17.459 | 0.303 | air | asphere |
| 3 | infinity | 0.012 | air | stop |
| 4 | 70.883 | 0.365 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.652 | 0.042 | air | asphere |
| 6 | -5.692 | 0.2 | 1.669 / 19.5 | element 3, asphere |
| 7 | -12.142 | 0.054 | air | asphere |
| 8 | -7.38 | 0.312 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.617 | 0.035 | air | asphere |
| 10 | 0.66 | 0.564 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.607 | 0.035 | air | asphere |
| 12 | -0.386 | 0.2 | 1.669 / 19.5 | element 6, asphere |
| 13 | -0.65 | 0.035 | air | asphere |
| 14 | 0.315 | 0.25 | 1.544 / 55.9 | element 7, asphere |
| 15 | 0.25 | 0.55 | air | asphere |
| 16 | infinity | 0.11 | 1.517 / 64.2 |  |
| 17 | infinity | 0.128 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 7.4749E-02 | 6.0276E-05 | -1.6698E-02 | 6.4962E-03 | 0 | 0 | 0 |
| 2 | -3.1437 | 1.4503E-01 | -6.9494E-02 | 6.577E-04 | 1.2796E-02 | 0 | 0 | 0 |
| 4 | -1 | -5.2002E-02 | -4.5487E+00 | 3.9188E+01 | -1.5435E+02 | 0 | 0 | 0 |
| 5 | -1.0059 | -5.8238E-01 | -3.9691E+00 | 1.3254E+01 | -2.5306E+01 | 0 | 0 | 0 |
| 6 | -1 | -2.6434E-01 | -2.3771E+00 | -1.1961E+01 | 6.0261E+01 | -1.0799E+02 | 0 | 0 |
| 7 | -1 | -7.5895E-02 | 5.527E-01 | -8.3495E+00 | 1.8397E+01 | -1.2869E+01 | 0 | 0 |
| 8 | -10 | -9.3623E-01 | 2.4385E+00 | -4.9369E+00 | 7.1266E+00 | -3.9218E+00 | 2.2838E-01 | 0 |
| 9 | -40 | -5.5935E-01 | 3.8225E-02 | 3.891E+00 | -2.7305E+01 | 7.5252E+01 | -9.512E+01 | 4.5098E+01 |
| 10 | -34.298 | -9.8183E-01 | 6.8249E-01 | 1.3035E+00 | -8.4364E-01 | -1.588E+00 | 1.0926E+00 | 0 |
| 11 | -2.2141 | -9.2628E-01 | 3.5771E+00 | -1.3638E+01 | 3.2077E+01 | -3.7264E+01 | 2.071E+01 | -4.4645E+00 |
| 12 | -11.6 | 5.7505E-01 | 1.6167E+00 | -7.1985E+00 | 1.073E+01 | -8.2797E+00 | 3.2329E+00 | -4.9873E-01 |
| 13 | -8.8769 | 2.1744E+00 | -4.2893E+00 | 4.3675E+00 | -2.6519E+00 | 9.4434E-01 | -1.7964E-01 | 1.3904E-02 |
| 14 | -8.3128 | 4.4082E-01 | -9.1383E-01 | 3.342E-01 | 1.4081E-01 | -1.2814E-01 | 3.2381E-02 | -2.8357E-03 |
| 15 | -4.028 | 2.5885E-01 | -7.4047E-01 | 6.8697E-01 | -3.554E-01 | 1.0304E-01 | -1.5324E-02 | 9.0145E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 22.06 | mm | 0.176 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -16.22 | mm | 0.13 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.03 | mm | 0.00824 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 0.69 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.03 | mm | 0.0162 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 6.31 | mm | 0.0505 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

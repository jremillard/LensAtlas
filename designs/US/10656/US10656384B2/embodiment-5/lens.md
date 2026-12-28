# Wide-angle lens, 6 elements, 3.099 mm, f/1.85

- lens: US10656384B2/embodiment-5
- source: US10656384B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.099
- f_number: 1.85
- half_field_deg: 46.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 6 elements and 8 aspheric surfaces. The focal length is 3.099 mm at f/1.85, with a half field
of 46.75 degrees.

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
- Half field: 46.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.275 | 0.5 | 1.806 / 40.93 | element 1 |
| 2 | 4.295 | 0.975 | air |  |
| 3 | 6.53 | 1.543 | 1.651 / 21.51 | element 2, asphere |
| 4 | 2.685 | 2.73 | air | asphere |
| 5 | 13.808 | 4.2 | 1.801 / 34.97 | element 3 |
| 6 | -7.052 | 0.781 | air |  |
| 7 | infinity | 3.772 | air | stop |
| 8 | 8.723 | 1.885 | 1.535 / 56.12 | element 4, asphere |
| 9 | -4.376 | 0.05 | air | asphere |
| 10 | -5.417 | 0.75 | 1.651 / 21.51 | element 5, asphere |
| 11 | 7.278 | 0.05 | air | asphere |
| 12 | 5.946 | 1.984 | 1.535 / 56.12 | element 6, asphere |
| 13 | -6.308 | 3.57 | air | asphere |
| 14 | infinity | 0.71 | 1.517 / 64.17 |  |
| 15 | infinity | -0.007322 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -3.952082 | 6.436711E-03 | -4.09E-04 | 1.66E-05 | -5.35E-07 |
| 4 | -0.670741 | 8.8735E-03 | -7.72E-04 | -1.05E-05 | -1.05E-07 |
| 8 | 0 | -1.54E-05 | 4.286E-04 | -1.36E-04 | 0 |
| 9 | -2.772091 | -3.227E-03 | -3.44E-04 | 3.05E-05 | 0 |
| 10 | 0.636053 | -2.407E-03 | -1.85E-04 | 1.215E-04 | 0 |
| 11 | -2.163589 | 1.3969E-03 | 8.48E-05 | -9.67E-07 | 0 |
| 12 | 1.912412 | 6.602E-04 | -2.08E-04 | 0 | 0 |
| 13 | -1.357917 | 1.5171E-03 | 1.289E-04 | 1.03E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.099 | mm | 0.0124 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.

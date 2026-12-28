# Wide-angle lens, 4 elements, 0.95 mm, f/2.04

- lens: US11237362B2/embodiment-4
- source: US11237362B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.95
- f_number: 2.04
- half_field_deg: 51
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 0.95 mm at f/2.04, with a half field of 51
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.604 | 0.25 | 1.545 / 56.1 | element 1, asphere |
| 2 | 2.023 | 0.179 | air | asphere |
| 3 | infinity | 0.102 | air | stop |
| 4 | -3.997 | 0.799 | 1.544 / 56 | element 2, asphere |
| 5 | -1.127 | 0.171 | air | asphere |
| 6 | infinity | -0.141 | air |  |
| 7 | 1.132 | 1.005 | 1.544 / 56 | element 3, asphere |
| 8 | -0.396 | 0.067 | air | asphere |
| 9 | -0.293 | 0.458 | 1.669 / 19.4 | element 4, asphere |
| 10 | -0.673 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.332 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -72.036 | 1.666E+00 | -2.6705E+00 | -3.2417E+00 | 4.2689E+01 | -1.0578E+02 | 8.6563E+01 | 0 |
| 2 | 0 | 3.3538E+00 | 1.7269E+02 | -7.2854E+03 | 1.6674E+05 | -2.2047E+06 | 1.6813E+07 | -6.6944E+07 |
| 4 | 0 | 8.941E-01 | 7.9603E+00 | -5.2243E+01 | 9.837E+01 | 0 | 0 | 0 |
| 5 | 0 | -1.5952E+00 | 1.3025E+01 | -5.7998E+01 | 1.4802E+02 | -1.9252E+02 | 9.905E+01 | 0 |
| 7 | -25.796 | 2.7747E-01 | 2.4967E+00 | -2.0586E+01 | 7.9577E+01 | -1.8745E+02 | 2.6518E+02 | -2.0454E+02 |
| 8 | -3.3947 | 1.8644E-01 | -8.6527E+00 | 6.443E+01 | -2.471E+02 | 5.4857E+02 | -7.1202E+02 | 5.023E+02 |
| 9 | -2.3994 | 6.8011E-01 | -9.6345E+00 | 7.7312E+01 | -3.3227E+02 | 8.441E+02 | -1.3147E+03 | 1.2366E+03 |
| 10 | -0.91149 | 1.2383E+00 | -8.5001E-01 | -4.2918E+00 | 4.2061E+01 | -1.5868E+02 | 3.2621E+02 | -3.8418E+02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 1.0553E+08 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 6.5779E+01 | 0 |
| 8 | -1.4812E+02 | 0 |
| 9 | -6.4368E+02 | 1.4181E+02 |
| 10 | 2.4303E+02 | -6.3874E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.6 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

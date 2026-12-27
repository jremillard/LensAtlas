# Miniature camera lens, 3 elements, 1.26 mm, f/2.1

- lens: US11977273B2/embodiment-2
- source: US11977273B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.26
- f_number: 2.1
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens from the patent "Optical lens system and photographing module". It has 3
elements and 6 aspheric surfaces. The focal length is 1.26 mm at f/2.1, with a half field of 38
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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.066 | air | stop |
| 2 | 0.595 | 0.288 | 1.544 / 56 | element 1, asphere |
| 3 | -7.403 | 0.135 | air | asphere |
| 4 | -0.365 | 0.155 | 1.643 / 22.5 | element 2, asphere |
| 5 | -0.423 | 0.121 | air | asphere |
| 6 | 1.114 | 0.193 | 1.544 / 56 | element 3, asphere |
| 7 | 0.732 | 0.103 | air | asphere |
| 8 | infinity | 0.145 | 1.517 / 64.2 |  |
| 9 | infinity | 0.13 | air |  |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6053 | -8.5255E-01 | 4.2525E+01 | -6.8305E+02 | 5.0635E+03 | -5.465E+04 | 6.3839E+05 | -3.064E+06 |
| 3 | 63.351 | -1.3898E+00 | -3.6562E+01 | 1.9974E+02 | 6.5645E+02 | -6.2402E+03 | -6.892E+04 | 2.8933E+05 |
| 4 | -0.88292 | -1.3801E+00 | 1.6213E+01 | 7.6463E+02 | -6.0966E+03 | 2.6883E+03 | 5.6132E+04 | -1.944E+05 |
| 5 | -2.7475 | -3.2866E+00 | 4.4679E+01 | 4.9672E+01 | 6.9302E+02 | -7.7977E+03 | 5.5869E+03 | -1.017E+04 |
| 6 | 2.7352 | -5.1094E+00 | 2.3024E+01 | -8.6378E+01 | 1.0846E+01 | 6.1827E+02 | -3.8048E+02 | -5.1441E+03 |
| 7 | -10.89 | -1.8046E+00 | 4.2517E+00 | -9.1283E+00 | 7.5839E+00 | -6.9477E+01 | 3.1037E+02 | -4.5063E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.26 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.02 | mm | 0.00816 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 109.8 | mm | 0.878 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.76 | mm | 0.0381 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.08 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element2` (calculated 90.2566), `bf` (calculated 0.787713). The patent means something else, or
  the number was misread.

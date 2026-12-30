# Camera lens, 6 elements, 1.26 mm

- lens: US9019634B2/example-3
- source: US9019634B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.26
- f_number: 2
- half_field_deg: 93.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 1.26 mm.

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
- Half field: 93.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.7039 | 1.23161 | 1.883 / 40.8 | element 1 |
| 2 | 4.8927 | 3.64353 | air |  |
| 3 | -24.3483 | 0.89999 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 1.8993 | 2.8158 | air | asphere |
| 5 | -670.4895 | 2.57933 | 1.614 / 25.5 | element 3, asphere |
| 6 | -5.5631 | 1.15501 | air | asphere |
| 7 | infinity | 0.39756 | air | stop |
| 8 | 4.8908 | 3.15 | 1.6228 / 57.1 | element 4 |
| 9 | -4.8689 | 0.58713 | air |  |
| 10 | -3.8315 | 0.74999 | 1.9229 / 18.9 | element 5 |
| 11 | 18.8948 | 0.39375 | air |  |
| 12 | 4.0281 | 1.83749 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -3.1365 | 0.75 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.1107 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 3 | -1 | 9.1257393E-05 | -7.7836115E-04 | -2.7070206E-04 | -6.9600813E-05 | 2.054583E-05 | 1.9019799E-06 |
| 4 | -1 | -1.3310763E-03 | 4.0606486E-03 | 8.3034812E-04 | 4.6466358E-04 | -2.2646755E-05 | -2.989841E-05 |
| 5 | -1 | 1.2157838E-04 | -1.9606748E-04 | 5.7509224E-04 | 4.967897E-04 | 1.346721E-04 | -5.774273E-05 |
| 6 | -1 | -6.1820599E-04 | 2.1029239E-04 | 2.2294058E-04 | 9.0450911E-05 | 6.2226563E-05 | -6.2468217E-06 |
| 12 | -1 | -5.0590132E-03 | -2.0515757E-03 | 1.5974456E-04 | 3.2090727E-04 | 1.4895527E-04 | -7.0816505E-06 |
| 13 | -1 | -1.5087804E-03 | 4.4889384E-03 | 1.0901659E-03 | 1.859138E-04 | 3.5366868E-05 | 2.4235106E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.26 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
- Surface 12, A7: the exponent and the next number run together in the text (E-04-1.4895527E-04), so
  its sign is not certain. The plus sign is used: the light spot is about 6 times smaller with it
  than with a minus sign.

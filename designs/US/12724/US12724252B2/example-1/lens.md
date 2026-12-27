# Camera lens, 8 elements, 18.4 mm, f/5.72

- lens: US12724252B2/example-1
- source: US12724252B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.4
- f_number: 5.72
- half_field_deg: 19.63
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and
method for manufacturing the zoom optical system". It has 8 elements and 7 aspheric surfaces. The
focal length is 18.4 mm at f/5.72, with a half field of 19.63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.629 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -357.725 | 1.2 | 1.69343 / 53.3 | element 1, asphere |
| 2 | 6.954 | 2.756 | air | asphere |
| 3 | 12.294 | 2.3 | 1.90043 / 37.38 | element 2 |
| 4 | 28.572 | 8.153 | air |  |
| 5 | infinity | 1 | air |  |
| 6 | infinity | 0.7 | air | stop |
| 7 | 7.133 | 2.598 | 1.497 / 81.61 | element 3 |
| 8 | -41.896 | 0.221 | air |  |
| 9 | 12.222 | 1.449 | 1.5311 / 55.91 | element 4, asphere |
| 10 | 12.544 | 0.852 | air | asphere |
| 11 | -32.13 | 2.22 | 1.497 / 81.61 | element 5 |
| 12 | -6.73 | 0.9 | 1.860999 / 37.1 | element 6 |
| 13 | -21.076 | 7.266 | air | asphere |
| 14 | -10.583 | 1.2 | 1.88202 / 37.23 | element 7, asphere |
| 15 | -14.489 | 5 | air | asphere |
| 16 | 111.344 | 3.056 | 1.95375 / 32.33 | element 8 |
| 17 | -162.063 | 8.587137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1 | 1.5424E-06 | -8.3988E-08 | -3.0649E-10 | 4.4239E-12 |
| 2 | -0.364 | -6.44E-05 | -8.2111E-07 | -7.4721E-09 | -4.0071E-10 |
| 9 | 0 | -1.7502E-04 | -4.9201E-07 | 5.436E-07 | -4.5297E-11 |
| 10 | 0 | -2.7091E-04 | 3.989E-08 | 4.1729E-07 | 4.0626E-08 |
| 13 | 0 | 4.6801E-04 | 1.0244E-05 | 1.2203E-07 | -1.5857E-10 |
| 14 | -0.014 | 3.5436E-04 | -2.4094E-06 | 7.1549E-09 | -6.6462E-11 |
| 15 | -0.146 | 3.225E-04 | -1.9429E-06 | 7.6924E-10 | 1.5871E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.4 | mm | 0.0736 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 8.581 | mm | 0.0343 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.629 deg | 19.629 | mm | 0.393 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 6.50772). The patent means something else, or the number was misread.

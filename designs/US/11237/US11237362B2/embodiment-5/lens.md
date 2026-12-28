# Wide-angle lens, 4 elements, 0.96 mm, f/2.04

- lens: US11237362B2/embodiment-5
- source: US11237362B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.96
- f_number: 2.04
- half_field_deg: 51
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 0.96 mm at f/2.04, with a half field of 51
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
| 1 | -2.172 | 0.25 | 1.545 / 56.1 | element 1, asphere |
| 2 | 1.221 | 0.18 | air | asphere |
| 3 | infinity | 0.095 | air | stop |
| 4 | -5.281 | 0.838 | 1.544 / 56 | element 2, asphere |
| 5 | -1.088 | 0.03 | air | asphere |
| 6 | 1.2 | 1.008 | 1.544 / 56 | element 3, asphere |
| 7 | -0.421 | 0.074 | air | asphere |
| 8 | -0.3 | 0.357 | 1.669 / 19.4 | element 4, asphere |
| 9 | -0.673 | 0.43 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -99 | 2.2278E+00 | -1.1346E+01 | 7.7001E+01 | -3.9937E+02 | 1.2899E+03 | -2.23E+03 | 1.554E+03 |
| 2 | 0 | -1.5614E+00 | 5.5269E+02 | -2.3588E+04 | 5.7614E+05 | -8.308E+06 | 6.9689E+07 | -3.1086E+08 |
| 4 | 0 | 7.414E-01 | 7.7492E+00 | -4.2029E+01 | 6.6424E+01 | 0 | 0 | 0 |
| 5 | 0 | -1.012E+00 | 6.2422E+00 | -2.6803E+01 | 6.8645E+01 | -8.23E+01 | 3.7724E+01 | 0 |
| 6 | -32.236 | 9.2499E-01 | -4.6914E+00 | 2.0332E+01 | -6.8215E+01 | 1.5016E+02 | -2.0122E+02 | 1.5121E+02 |
| 7 | -4.7117 | -2.0957E+00 | 1.7385E+01 | -8.4218E+01 | 2.3425E+02 | -3.8508E+02 | 3.6794E+02 | -1.8574E+02 |
| 8 | -2.4259 | -8.1548E-01 | 1.2564E+01 | -6.5207E+01 | 1.7802E+02 | -2.6508E+02 | 1.8932E+02 | -1.1204E+01 |
| 9 | -0.91682 | 1.1386E+00 | -2.2953E-01 | 1.6635E+00 | -1.4043E+01 | 4.4274E+01 | -7.1367E+01 | 5.7783E+01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 5.6452E+08 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | -4.947E+01 | 0 |
| 7 | 3.7484E+01 | 0 |
| 8 | -6.3391E+01 | 2.6103E+01 |
| 9 | -1.9066E+01 | 5.5543E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.4 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.73 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.32 | mm | 0.0106 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

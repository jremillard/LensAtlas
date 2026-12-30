# Miniature camera lens, 4 elements, 1.92 mm, f/2.08

- lens: US12674962B2/example-3
- source: US12674962B2
- example: Example 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.92
- f_number: 2.08
- half_field_deg: 44.09
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens assembly and
photographing module". It has 4 elements and 8 aspheric surfaces. The focal length is 1.92 mm at
f/2.08, with a half field of 44.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.08 (focal length divided by entrance pupil diameter).
- Half field: 44.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop |
| 2 | 0.901 | 0.29 | 1.54 / 55.99 | element 1, asphere |
| 3 | 2.347 | 0.223 | air | asphere |
| 4 | 10.820 | 0.184 | 1.67 / 19.24 | element 2, asphere |
| 5 | 6.818 | 0.15 | air | asphere |
| 6 | -1.156 | 0.38 | 1.54 / 55.99 | element 3, asphere |
| 7 | -0.710 | 0.113 | air | asphere |
| 8 | 0.711 | 0.25 | 1.54 / 55.99 | element 4, asphere |
| 9 | 0.466 | 0.358 | air | asphere |
| 10 | infinity | 0.145 | 1.52 / 64.17 | filter or cover glass |
| 11 | infinity | 0.411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -5.028 | 5.7787E-01 | 1.2142E+01 | -3.7343E+02 | 6.0274E+03 | -5.9433E+04 | 3.6465E+05 | -1.3601E+06 | 2.8237E+06 | -2.5045E+06 | 3.7479E+03 | 1.0982E+04 | -1.2222E+05 | -5.4294E+04 | 0 |
| 3 | -47.502 | 2.9398E-01 | -5.9956E+00 | 1.2254E+02 | -2.0892E+03 | 2.141E+04 | -1.3497E+05 | 5.0968E+05 | -1.0601E+06 | 9.3536E+05 | -1.142E+03 | 4.9022E+03 | -4.5071E+04 | 4.0523E+04 | 0 |
| 4 | 80.231 | -8.372E-01 | 2.8252E+00 | -1.2437E+02 | 1.6607E+03 | -1.2974E+04 | 6.1738E+04 | -1.8181E+05 | 3.2025E+05 | -2.6559E+05 | -1.6188E+03 | 8.8256E+03 | 3.9656E+04 | 1.6696E+05 | 0 |
| 5 | -1.3339 | -1.0315E-01 | 5.5124E-01 | -6.7201E+01 | 8.5891E+02 | -5.831E+03 | 2.369E+04 | -5.7797E+04 | 7.9036E+04 | -4.6414E+04 | -2.6407E+01 | -9.6217E+01 | -9.9948E+01 | -5.2574E+02 | 0 |
| 6 | -12.483 | 1.3306E-01 | -1.5736E+00 | -1.7712E+01 | 3.206E+02 | -1.8587E+03 | 5.5943E+03 | -9.4264E+03 | 8.4833E+03 | -3.213E+03 | -4.0112E+01 | 0 | 0 | 0 | 0 |
| 7 | -1.0227 | -4.2667E-01 | 1.4354E+00 | 1.7976E+01 | -1.9433E+02 | 8.7981E+02 | -2.0782E+03 | 2.6874E+03 | -1.815E+03 | 5.0274E+02 | -2.5935E-01 | 0 | 0 | 0 | 0 |
| 8 | -1.0031 | -3.121E+00 | 8.4316E+00 | -1.6842E+01 | 8.9256E+00 | 7.5376E+01 | -2.9321E+02 | 5.8384E+02 | -7.5449E+02 | 6.7178E+02 | -4.1748E+02 | 1.7842E+02 | -5.0074E+01 | 8.3194E+00 | -6.2052E-01 |
| 9 | -1.0012 | -3.8465E+00 | 1.3039E+01 | -4.0085E+01 | 1.0001E+02 | -1.9471E+02 | 2.9111E+02 | -3.3127E+02 | 2.8439E+02 | -1.8195E+02 | 8.5094E+01 | -2.817E+01 | 6.2404E+00 | -8.2858E-01 | 4.9804E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.92 | mm | 0.0328 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.17, 1.544 for 1.54 /
  55.99, 1.671 for 1.67 / 19.24 the focal length is 1.928 mm and the rays meet; with the printed
  ones it is 1.946 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.

# Miniature camera lens, 6 elements, 3.06 mm, f/2.6

- lens: US9277152B2/embodiment-5
- source: US9277152B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.06
- f_number: 2.6
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.06 mm at f/2.6, with a half field of 41.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.092 | 0.324 | 1.535 / 55.7 | element 1, asphere |
| 2 | 3.629 | 0.058 | air | asphere |
| 3 | 1.775 | 0.278 | 1.544 / 55.9 | element 2, asphere |
| 4 | 5.286 | 0.05 | air | asphere |
| 5 | infinity | 0.161 | air | stop |
| 6 | 4.439 | 0.274 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.33 | 0.241 | air | asphere |
| 8 | -10.338 | 0.642 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.759 | 0.237 | air | asphere |
| 10 | 1.506 | 0.24 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.332 | 0.607 | air | asphere |
| 12 | 1.155 | 0.288 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.866 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.0812 | -2.1732E-02 | 1.2337E-01 | -3.2001E-01 | 3.826E-01 | -1.6036E-01 | 0 | 0 |
| 2 | 3 | -3.7909E-01 | 8.5777E-01 | -1.5472E+00 | 1.9119E+00 | -9.1023E-01 | 0 | 0 |
| 3 | 0.73731 | -4.2918E-01 | 7.0156E-01 | -1.4128E+00 | 1.8718E+00 | -2.2008E-01 | -9.9085E-01 | 0 |
| 4 | 47.993 | -2.8157E-01 | -1.0829E-01 | 1.1262E-01 | -2.4241E-01 | 2.4406E+00 | -4.1227E+00 | 0 |
| 6 | -9.8418 | -3.3351E-01 | -4.1209E-02 | 1.0656E-01 | 1.8418E-01 | 2.5876E-01 | 4.4405E-01 | 0 |
| 7 | -6.816 | -1.1754E-01 | -2.5794E-02 | 9.5758E-02 | -6.3277E-02 | 1.6227E-01 | -1.5331E-01 | 0 |
| 8 | -10 | 8.7992E-02 | -7.2116E-02 | 3.8815E-01 | -7.1702E-01 | 6.0552E-01 | -2.0736E-01 | 0 |
| 9 | -10 | -2.4087E-01 | 2.4791E-01 | -1.5424E-01 | 1.4101E-01 | -3.8354E-02 | -9.7818E-03 | 0 |
| 10 | -4.5172 | -1.2843E-02 | -1.9117E-01 | 1.394E-01 | -4.5867E-02 | 5.8148E-03 | -1.0825E-03 | 0 |
| 11 | -4.6096 | 9.3295E-02 | -3.203E-01 | 3.0384E-01 | -1.7106E-01 | 5.9422E-02 | -1.2003E-02 | 1.0726E-03 |
| 12 | -2.5463 | -2.1855E-01 | 3.4027E-02 | 1.9658E-02 | -1.0475E-02 | 2.1743E-03 | -2.1449E-04 | 8.1231E-06 |
| 13 | -2.1516 | -2.079E-01 | 1.0433E-01 | -4.3826E-02 | 1.2966E-02 | -2.3838E-03 | 2.4273E-04 | -1.039E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.06 | mm | 0.0122 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 32.29 | mm | 0.258 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.78 | mm | 0.0382 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.07 | mm | 0.0646 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.79 | mm | 0.0303 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -41.91 | mm | 0.335 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.89 | mm | 0.0791 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

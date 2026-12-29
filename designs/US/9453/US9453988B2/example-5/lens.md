# Camera lens, 6 elements, 4.82 mm

- lens: US9453988B2/example-5
- source: US9453988B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.82
- f_number: 1.6
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 5 aspheric surfaces. The focal length is 4.82 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.9955 | 0.9 | 1.755 / 52.3 | element 1 |
| 2 | 3.6551 | 2.79976 | air |  |
| 3 | 7.9209 | 3.80004 | 1.83481 / 42.7 | element 2 |
| 4 | -7.8101 | 0.2 | air |  |
| 5 | infinity | 0.8001 | air | stop |
| 6 | -4.8193 | 1.2705 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 131.9058 | 2 | 1.53114 / 55.4 | element 4, asphere |
| 8 | -4.2259 | 0.22002 | air | asphere |
| 9 | 6.9079 | 2.85495 | 1.53114 / 55.4 | element 5, asphere |
| 10 | -3.83 | 1.10002 | 1.6336 / 23.6 | element 6, asphere |
| 11 | 29.9979 | 1 | air |  |
| 12 | infinity | 1 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.86903 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | -9.5471146E-04 | -2.9092858E-03 | -5.5037828E-04 | 2.9282939E-04 | 1.6364959E-04 | 4.2920124E-06 | -2.01401E-05 |
| 7 | -4.1504 | -1.6904817E-02 | -9.9659199E-03 | -1.2175942E-03 | 7.3771743E-04 | 1.3364769E-03 | 4.0298565E-04 | -3.4438961E-04 |
| 8 | 0 | 0 | 5.6374772E-04 | 0 | 0 | 0 | 0 | 0 |
| 9 | -1 | -9.0740695E-04 | -9.2729786E-04 | -2.1192793E-03 | 1.4498944E-03 | -4.1873995E-04 | 5.7840005E-05 | 0 |
| 10 | -1 | -2.4351784E-02 | 3.6806225E-02 | -1.8341991E-02 | 5.870869E-03 | -1.1283225E-03 | 3.9903254E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -6.5075978E-07 |
| 7 | 3.9939404E-05 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.82 | mm | 0.0193 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

# Camera lens, 12 elements, 6.29 mm, f/2.89

- lens: US9575295B2/example-4
- source: US9575295B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.29
- f_number: 2.89
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 10 aspheric surfaces. The focal length is 6.29 mm at f/2.89, with a half field of 43
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.9514 | 1.11 | 1.91082 / 35.25 | element 1 |
| 2 | 34.1809 | 6.848 | 1.59282 / 68.63 | element 2 |
| 3 | -262.5234 | 0.1 | air |  |
| 4 | 33.0235 | 4.8083 | 1.6968 / 55.53 | element 3 |
| 5 | 147.2183 | 0.3998 | air |  |
| 6 | 50.7463 | 0.7 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 7.0323 | 5.2 | air | asphere |
| 8 | -20.2361 | 0.7 | 1.881 / 40.14 | element 5 |
| 9 | 383.885 | 0.1 | air |  |
| 10 | 27.0189 | 2.1998 | 1.95906 / 17.47 | element 6 |
| 11 | -82.7255 | 20.9634 | air |  |
| 12 | infinity | 2.3 | air | stop |
| 13 | 11.544 | 3.5 | 1.8061 / 40.73 | element 7, asphere |
| 14 | 74.0108 | 0.1 | air | asphere |
| 15 | 14.2491 | 3.274 | 1.497 / 81.54 | element 8 |
| 16 | -79.735 | 0.5 | 1.80518 / 25.42 | element 9 |
| 17 | 8.1859 | 1.75 | air |  |
| 18 | 12.0576 | 4.3389 | 1.55332 / 71.68 | element 10, asphere |
| 19 | -11.1797 | 4.2302 | air | asphere |
| 20 | 50.4826 | 0.7 | 1.6968 / 55.46 | element 11, asphere |
| 21 | 11.1595 | 2.2749 | air | asphere |
| 22 | 168.0488 | 3.4568 | 1.73077 / 40.5 | element 12, asphere |
| 23 | -23.9873 | 2 | air | asphere |
| 24 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 1.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 1.2825304E-05 | -7.8085058E-06 | -1.7786262E-06 | 3.6678329E-07 | -1.2927649E-08 | -5.4536453E-10 | -5.7205077E-11 |
| 7 | -1.23349809 | 2.708619E-04 | 5.4702442E-05 | -2.8122511E-05 | 5.2355782E-06 | -7.1954727E-08 | -7.6695831E-08 | -2.7421191E-10 |
| 13 | 0 | -1.2622651E-04 | 2.1794843E-05 | -4.0880463E-06 | -1.052732E-07 | 1.5888733E-07 | -3.6233252E-09 | -4.6621623E-09 |
| 14 | 0 | -1.3962311E-04 | 3.3183902E-05 | -4.0273441E-06 | 2.4346957E-07 | -5.6599627E-09 | 1.5266823E-08 | 2.3893256E-09 |
| 18 | 0 | -4.147199E-04 | 3.9635342E-05 | -9.6823531E-06 | 1.3151805E-06 | 1.168732E-07 | -6.6017591E-08 | 6.4438433E-09 |
| 19 | 0 | -2.2698395E-05 | 1.4286123E-06 | 1.7262095E-06 | -9.2435001E-07 | -1.0569312E-07 | 5.0538828E-08 | -5.0218638E-09 |
| 20 | 0 | -1.0217377E-03 | 7.32009E-05 | 2.7085958E-05 | 5.6063553E-07 | -6.9262902E-07 | -1.048301E-07 | 2.359407E-08 |
| 21 | 0 | -1.1927193E-03 | 1.1356867E-04 | 1.2963287E-05 | 2.7050713E-06 | -8.9891623E-08 | -3.5367283E-07 | 4.8554158E-08 |
| 22 | 0 | -9.3994838E-05 | -2.4112095E-11 | -8.1920008E-07 | -1.2246957E-06 | 2.0315204E-08 | 3.4554389E-08 | -4.6123582E-09 |
| 23 | 0 | 3.7545164E-04 | -7.3964773E-05 | 2.6692327E-06 | 2.9382396E-07 | -1.1992433E-07 | -2.336676E-08 | 3.3112825E-09 |

| surface | A11 | A12 |
|---|---|---|
| 6 | 1.2522615E-11 | -5.0198804E-13 |
| 7 | 1.759948E-09 | -1.239598E-10 |
| 13 | 6.3978275E-10 | -1.5195562E-11 |
| 14 | -1.2695238E-09 | 1.2502278E-10 |
| 18 | 0 | 0 |
| 19 | 0 | 0 |
| 20 | 0 | 0 |
| 21 | 0 | 0 |
| 22 | 0 | 0 |
| 23 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.29 | mm | 0.0252 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

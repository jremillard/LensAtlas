# Camera lens, 13 elements, 30.923 mm, f/3.51

- lens: US11906715B2/example-5
- source: US11906715B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.923
- f_number: 3.51
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 30.923 mm at f/3.51, with a half field of
43 degrees.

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
| 1 | 81.41749 | 1.05 | 1.81 / 41 | element 1, asphere |
| 2 | 16.87348 | 7.97 | air | asphere |
| 3 | -83.49248 | 1.5 | 1.497 / 81.59 | element 2 |
| 4 | 33.70011 | 2.445 | air |  |
| 5 | 66.56054 | 3 | 1.80811 / 22.69 | element 3 |
| 6 | 315.43341 | 7.68 | air |  |
| 7 | 45.10867 | 5.225 | 1.6968 / 55.53 | element 4 |
| 8 | -71.4295 | 6.11 | air |  |
| 9 | 28.19202 | 1 | 1.80166 / 44.28 | element 5 |
| 10 | 13.80947 | 6.711 | 1.6633 / 59.52 | element 6 |
| 11 | 303.42858 | 6.511 | air |  |
| 12 | infinity | 5 | air | stop |
| 13 | 46.29398 | 1.5 | 1.9007 / 37.05 | element 7 |
| 14 | 10.99195 | 5.01 | 1.56907 / 71.31 | element 8 |
| 15 | 199.2424 | 4.851 | air |  |
| 16 | -100.5058 | 5 | 1.58913 / 61.15 | element 9, asphere |
| 17 | -19.42692 | 1.241 | air | asphere |
| 18 | -198.74315 | 5.417 | 2.00272 / 19.32 | element 10 |
| 19 | -29.74449 | 1.01 | 1.738 / 32.33 | element 11 |
| 20 | 55.43413 | 3.631 | air |  |
| 21 | -89.84468 | 0.8 | 1.95906 / 17.47 | element 12 |
| 22 | 491.19263 | 3.002 | air |  |
| 23 | 70.08481 | 3.709 | 1.73909 / 54.09 | element 13 |
| 24 | -471043.65325 | 22.826 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.009 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.2281122E-07 | -8.0918552E-07 | 3.0894208E-08 | -1.4949584E-10 | 3.0853454E-11 | -8.0744135E-13 | -3.6267415E-14 |
| 2 | 0 | -1.0786505E-05 | -1.0264242E-06 | -1.2603954E-08 | 7.285053E-10 | -1.9552704E-10 | 1.5982032E-12 | 1.6462503E-13 |
| 16 | 0 | -3.7208403E-05 | 2.4918853E-06 | 8.2587863E-08 | -9.7105562E-08 | 1.8355715E-09 | 1.5177218E-09 | 2.6265178E-11 |
| 17 | 0 | -1.9193642E-05 | 2.9830437E-06 | -2.4788105E-07 | -5.0818631E-08 | 4.9197427E-09 | 1.3996079E-10 | -6.6449624E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 1 | -5.328293E-15 | -2.4053076E-16 | -2.0985747E-17 | 2.6891746E-18 | 8.5950377E-20 | 8.9705856E-21 | -5.1171638E-22 |
| 2 | -9.2532245E-14 | 1.0128245E-14 | -9.8589728E-16 | 3.6516714E-17 | 2.7693033E-18 | -9.0005895E-19 | 7.4637371E-20 |
| 16 | -1.5302546E-11 | -8.1345029E-13 | 9.2009885E-14 | 2.7738118E-15 | 2.8556468E-16 | -1.8855929E-16 | 3.091663E-17 |
| 17 | -6.7712184E-13 | -6.1036418E-14 | -2.8389102E-14 | 1.2053373E-15 | 1.9296208E-16 | 3.4420524E-17 | -3.0564156E-18 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 1 | -4.891772E-23 | 1.638855E-24 | 1.4937497E-26 |
| 2 | -2.4287075E-22 | -1.6686214E-22 | 3.6961748E-24 |
| 16 | 4.4502685E-20 | -2.8980417E-19 | 1.358704E-20 |
| 17 | -5.2642755E-19 | 5.9877719E-20 | -1.4280268E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.923 | mm | 0.124 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

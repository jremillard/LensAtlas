# Miniature camera lens, 5 elements, 4.133 mm, f/2.16

- lens: US9664880B2/example-4
- source: US9664880B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.133
- f_number: 2.16
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.133
mm at f/2.16, with a half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.209 | air | stop |
| 2 | 1.53957 | 0.729 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -7.99072 | 0.047 | air | asphere |
| 4 | -93.50848 | 0.274 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.40393 | 0.471 | air | asphere |
| 6 | 56.2963 | 0.276 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 48.12868 | 0.299 | air | asphere |
| 8 | -2.45974 | 0.684 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.26525 | 0.29 | air | asphere |
| 10 | 1.46117 | 0.304 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 0.81285 | 0.543 | air | asphere |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.632 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2447817 | 1.4568586E-01 | -3.4625009E+00 | 3.5077423E+01 | -2.2439302E+02 | 9.8694786E+02 | -3.0961294E+03 | 7.076357E+03 |
| 3 | -8.646902 | -1.9247788E-02 | 6.3507591E-01 | -3.6652973E+00 | 9.5617207E+00 | -9.1478385E+00 | -5.3736544E+00 | 1.3460583E+01 |
| 4 | -342923.85 | -1.3641053E-01 | 4.5679862E-02 | 9.8393728E+00 | -9.0160738E+01 | 4.4151338E+02 | -1.4138232E+03 | 3.2057861E+03 |
| 5 | 1.9557428 | -1.5228966E-01 | 7.620629E-01 | -1.9448044E+00 | 6.5099652E-01 | 7.9588837E+00 | -1.513413E+01 | 6.7904759E+00 |
| 6 | -1061301.4 | 2.2910942E-01 | -3.1058805E+00 | 8.4490761E+00 | -7.8024371E+00 | -8.9203264E+00 | 2.2916572E+01 | -7.388342E+00 |
| 7 | 1834.9144 | -5.2106468E-01 | 3.8460986E+00 | -2.5924451E+01 | 1.192524E+02 | -3.9340542E+02 | 9.4990107E+02 | -1.6905174E+03 |
| 8 | -8.7979516 | -1.5498721E-01 | 1.090334E+00 | -7.53627E+00 | 3.1963385E+01 | -9.3127879E+01 | 1.9618377E+02 | -3.0445938E+02 |
| 9 | -3.2607115 | -3.0419152E-01 | -8.4534199E-03 | 4.1324851E+00 | -1.8543773E+01 | 4.826255E+01 | -8.7545505E+01 | 1.1651796E+02 |
| 10 | -17.738035 | -1.1862716E-01 | -9.1938974E-01 | 3.433904E+00 | -7.9799109E+00 | 1.4356482E+01 | -1.9322473E+01 | 1.8942706E+01 |
| 11 | -3.3742284 | -8.0053529E-01 | 1.5532119E+00 | -2.1589058E+00 | 3.2715091E+00 | -4.9859184E+00 | 6.0674743E+00 | -5.3966234E+00 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -1.1895538E+04 | 1.4623944E+04 | -1.2810043E+04 | 7.5612434E+03 | -2.6866557E+03 | 4.324622E+02 |
| 3 | -2.5597489E+00 | 1.3277581E+01 | -5.4195847E+01 | 6.1989595E+01 | -2.7794421E+01 | 3.8136791E+00 |
| 4 | -5.32371E+03 | 6.4839335E+03 | -5.6366115E+03 | 3.2958054E+03 | -1.1544512E+03 | 1.8202052E+02 |
| 5 | 3.6205614E-01 | 1.1731765E+01 | -1.4975426E+01 | -2.5972218E+00 | 9.9507639E+00 | -3.3012781E+00 |
| 6 | -8.8866213E+00 | -1.186029E+01 | 3.3551473E+01 | -2.1183262E+01 | 3.2663373E+00 | 5.0944063E-01 |
| 7 | 2.2102027E+03 | -2.0922956E+03 | 1.392231E+03 | -6.162751E+02 | 1.6280676E+02 | -1.9459652E+01 |
| 8 | 3.4848759E+02 | -2.910634E+02 | 1.732611E+02 | -7.0006447E+01 | 1.7264673E+01 | -1.9622068E+00 |
| 9 | -1.146267E+02 | 8.2163635E+01 | -4.1541277E+01 | 1.3970422E+01 | -2.7894998E+00 | 2.4853258E-01 |
| 10 | -1.3378651E+01 | 6.7106307E+00 | -2.3250339E+00 | 5.2827322E-01 | -7.0913405E-02 | 4.2818804E-03 |
| 11 | 3.443854E+00 | -1.5622117E+00 | 4.9288989E-01 | -1.0300664E-01 | 1.2828875E-02 | -7.2033837E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.133 | mm | 0.0165 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.435 | mm | 0.0195 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.695 | mm | 0.0296 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -530.596 | mm | 4.24 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.978 | mm | 0.0318 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.028 | mm | 0.0322 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.366 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

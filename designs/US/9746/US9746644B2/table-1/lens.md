# Wide-angle lens, 7 elements, 4.302 mm, f/1.2

- lens: US9746644B2/table-1
- source: US9746644B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.302
- f_number: 1.2
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY., LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.302 mm at
f/1.2, with a half field of 60 degrees.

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
- Half field: 59.9968 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1079.499964 | 2.276 | 1.565 / 58 | element 1, asphere |
| 2 | 8.304149657 | 4.552 | air | asphere |
| 3 | 14.39130913 | 5.24 | 1.65 / 21.4 | element 2, asphere |
| 4 | 130.0869482 | 0.162 | air | asphere |
| 5 | 8.167310118 | 0.837 | 1.65 / 21.4 | element 3, asphere |
| 6 | 6.944477468 | 1.45 | air | asphere |
| 7 | infinity | 0.477 | air | stop |
| 8 | 121.5965254 | 2.002 | 1.565 / 58 | element 4, asphere |
| 9 | -5.755749302 | 1.515 | air | asphere |
| 10 | -86.27705938 | 4.271 | 1.565 / 58 | element 5, asphere |
| 11 | -3.942936258 | 0.05 | air | asphere |
| 12 | 4.867364751 | 0.3 | 1.65 / 21.4 | element 6, asphere |
| 13 | 2.220604983 | 0.211 | air | asphere |
| 14 | 1.892510651 | 1.118 | 1.65 / 21.4 | element 7, asphere |
| 15 | 2.224128115 | 1.4 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.917 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 25 | 5.236918E-06 | -3.014384E-08 | -2.4874E-10 | 1.17E-12 |
| 2 | -0.4711931 | -2.117558E-04 | -1.83867E-06 | 9.60591E-09 | -8.256E-11 |
| 3 | 1.531617 | 7.146736E-05 | 2.334364E-06 | -7.479362E-08 | 1.70157E-09 |
| 4 | -11.53034 | 4.353586E-04 | 1.400287E-05 | -1.688929E-07 | 3.829807E-08 |
| 5 | -2.915013 | 5.793768E-04 | 2.112652E-04 | -1.344586E-05 | 1.000482E-06 |
| 6 | 4.886991 | -3.756697E-04 | 3.901218E-04 | -4.925422E-05 | 4.139741E-06 |
| 8 | -34.59463 | -1.292614E-03 | -1.602381E-05 | -8.452359E-06 | 7.243999E-07 |
| 9 | -7.549291 | -5.583548E-03 | 1.94711E-04 | -1.486947E-05 | -6.501246E-08 |
| 10 | -50 | 1.240671E-04 | -4.949077E-05 | 2.088854E-06 | -1.438383E-08 |
| 11 | -1.740728 | 6.467538E-04 | -4.981838E-05 | 9.129031E-07 | 7.10855E-09 |
| 12 | -4.70965 | -1.872317E-03 | -1.523141E-05 | -2.169414E-06 | -2.308304E-08 |
| 13 | -4.509781 | -8.96731E-04 | -2.688331E-05 | -8.324958E-07 | -6.18425E-09 |
| 14 | -3.427137 | -3.189453E-03 | -1.058126E-05 | 1.760103E-06 | -4.730294E-08 |
| 15 | -3.215123 | -2.815022E-03 | 1.88458E-05 | -1.017223E-08 | 3.66E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3019 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.53 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 24.25 | mm | 0.194 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -97.07 | mm | 0.777 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.75 | mm | 0.078 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.16 | mm | 0.0573 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.52 | mm | 0.0522 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.29 | mm | 0.0663 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated 24.4581), `f_element6` (calculated -6.57621),
  `f_element7` (calculated 8.38772): element of n=1.65 or 2.003 gives a focal length about 1% longer
  than printed, consistently; the printed value fits an index at 555 nm, not the listed one.

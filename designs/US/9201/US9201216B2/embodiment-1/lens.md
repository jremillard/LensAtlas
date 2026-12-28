# Miniature camera lens, 6 elements, 3.73 mm, f/2.2

- lens: US9201216B2/embodiment-1
- source: US9201216B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.2
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.73 mm at f/2.2, with a half field of 37.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.887 | 0.343 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.318 | 0.216 | air | asphere |
| 3 | infinity | -0.177 | air | stop |
| 4 | 1.088 | 0.443 | 1.544 / 55.9 | element 2, asphere |
| 5 | 4.854 | 0.05 | air | asphere |
| 6 | 5.099 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.434 | 0.272 | air | asphere |
| 8 | 11.525 | 0.354 | 1.544 / 55.9 | element 4, asphere |
| 9 | -5.404 | 0.541 | air | asphere |
| 10 | -1.741 | 0.325 | 1.64 / 23.3 | element 5, asphere |
| 11 | -3.063 | 0.173 | air | asphere |
| 12 | 1.608 | 1 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.453 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.223 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.42721 | -5.4031E-02 | 5.9177E-02 | -1.0589E-01 | 1.4137E-01 | -9.3821E-02 | 3.432E-02 | 0 |
| 2 | -7.139 | -1.7315E-01 | 2.8878E-02 | 1.2407E-01 | -2.4389E-02 | -5.1438E-02 | 3.6685E-02 | 0 |
| 4 | -4.3409 | -1.3845E-02 | -5.9499E-03 | -7.6694E-02 | 2.0129E-02 | 9.5847E-02 | -1.6624E-01 | 0 |
| 5 | 4.6581 | -2.9771E-02 | 1.2998E-01 | -7.9203E-01 | 1.5469E-01 | 1.1399E+00 | -7.9308E-01 | 0 |
| 6 | -18.839 | -2.1825E-01 | 3.5191E-01 | -3.3747E-01 | -4.4605E-01 | 1.4191E+00 | -7.8293E-01 | 0 |
| 7 | -11.488 | -9.9796E-02 | 2.9299E-01 | -5.1716E-01 | 1.1826E+00 | -1.3868E+00 | 6.3741E-01 | 0 |
| 8 | -4.2103 | -3.2154E-02 | -1.7932E-01 | 4.0532E-01 | -5.4477E-01 | 8.555E-03 | 6.6292E-01 | -4.2904E-01 |
| 9 | -0.98252 | 2.3481E-02 | -2.2218E-01 | 4.6796E-01 | -6.9547E-01 | 4.9832E-01 | -1.1544E-01 | 0 |
| 10 | -0.23812 | 1.1447E-01 | -4.2201E-01 | 1.168E+00 | -2.6388E+00 | 3.39E+00 | -2.3165E+00 | 6.3539E-01 |
| 11 | 3.0534 | -3.0654E-01 | 7.6871E-01 | -1.2423E+00 | 1.2329E+00 | -7.3118E-01 | 2.3069E-01 | -2.8966E-02 |
| 12 | -20 | -1.1913E-01 | 5.7962E-02 | -1.4355E-02 | 8.3195E-04 | 3.3814E-04 | -6.3671E-05 | 3.1667E-06 |
| 13 | -5.8181 | -5.3305E-02 | 1.8193E-02 | -4.6816E-03 | 7.9393E-04 | -8.9826E-05 | 4.484E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.44 | mm | 0.0835 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.54 | mm | 0.0603 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.81 | mm | 0.0545 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.97 | mm | 0.0558 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 21.83 | mm | 0.175 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.

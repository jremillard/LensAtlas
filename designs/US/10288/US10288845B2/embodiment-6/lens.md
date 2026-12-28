# Camera lens, 5 elements, 11.99 mm, f/2.68

- lens: US10288845B2/embodiment-6
- source: US10288845B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.99
- f_number: 2.68
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 11.99 mm at f/2.68, with a half field of 12.5 degrees.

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
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.962 | air | stop |
| 2 | 3.012 | 2.113 | 1.545 / 56 | element 1, asphere |
| 3 | -8.961 | 0.05 | air | asphere |
| 4 | -7.745 | 0.35 | 1.639 / 23.3 | element 2, asphere |
| 5 | 5.941 | 0.559 | air | asphere |
| 6 | -7.105 | 0.35 | 1.614 / 26 | element 3, asphere |
| 7 | -100 | 0.05 | air | asphere |
| 8 | 6.913 | 0.645 | 1.671 / 19.3 | element 4, asphere |
| 9 | -65.172 | 2.845 | air | asphere |
| 10 | -16.994 | 0.35 | 1.544 / 56 | element 5, asphere |
| 11 | 12.292 | 0.404 | air | asphere |
| 12 | infinity | 0.6 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 2.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.091621 | 3.3553E-04 | 2.5711E-05 | -1.1095E-05 | -2.4628E-06 | 1.4412E-07 | 0 | 0 |
| 3 | -22.512 | 9.293E-03 | -5.8522E-03 | 2.544E-03 | -5.6052E-04 | 4.8371E-05 | 0 | 0 |
| 4 | 6.2189 | 2.1456E-02 | -8.2987E-03 | 4.1818E-03 | -1.0208E-03 | 9.3338E-05 | 0 | 0 |
| 5 | -73.235 | 6.4106E-02 | -3.5309E-02 | 1.7395E-02 | -4.383E-03 | 4.3447E-04 | 0 | 0 |
| 6 | 13.443 | 1.2634E-01 | -1.1371E-01 | 6.1413E-02 | -2.1637E-02 | 4.493E-03 | -3.8668E-04 | 0 |
| 7 | -62.824 | 1.5977E-01 | -1.8641E-01 | 1.2317E-01 | -4.9907E-02 | 1.1154E-02 | -1.0313E-03 | 0 |
| 8 | 10.998 | 1.1771E-02 | -6.2227E-02 | 5.6618E-02 | -2.5519E-02 | 5.7889E-03 | -5.4531E-04 | 0 |
| 9 | 17.735 | -3.5405E-02 | 2.1613E-02 | -1.3125E-02 | 7.2243E-03 | -2.4791E-03 | 4.1723E-04 | -2.7238E-05 |
| 10 | 64.461 | -1.0323E-01 | 2.6523E-02 | -2.2775E-03 | -6.47E-03 | 4.6314E-03 | -1.3596E-03 | 1.5016E-04 |
| 11 | 15.093 | -1.0091E-01 | 3.7037E-02 | -1.438E-02 | 3.8297E-03 | -5.0751E-04 | -3.008E-06 | 5.6791E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.99 | mm | 0.048 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.41 | mm | 0.0353 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.21 | mm | 0.0417 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.48 | mm | 0.0998 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.35 | mm | 0.0748 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.06 | mm | 0.104 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

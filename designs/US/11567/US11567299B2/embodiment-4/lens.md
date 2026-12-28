# Wide-angle lens, 7 elements, 6.164 mm, f/1.4

- lens: US11567299B2/embodiment-4
- source: US11567299B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.164
- f_number: 1.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Optical image capturing system". It has 7 elements and 14
aspheric surfaces. The focal length is 6.164 mm at f/1.4, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.251 | air | stop |
| 2 | 7.571412355 | 0.454 | 2.001 / 29.13 | element 1, asphere |
| 3 | -41.27187457 | 0.05 | air | asphere |
| 4 | -132.7014677 | 0.2 | 1.607 / 26.6 | element 2, asphere |
| 5 | 5.515367638 | 0.601 | air | asphere |
| 6 | 622.8272113 | 0.217 | 1.661 / 20.4 | element 3, asphere |
| 7 | 14.228786 | 0.05 | air | asphere |
| 8 | 13.26335107 | 1.71 | 1.565 / 58 | element 4, asphere |
| 9 | -5.144085663 | 1.651 | air | asphere |
| 10 | -2.216068882 | 0.695 | 1.565 / 58 | element 5, asphere |
| 11 | -3.487743797 | 0.05 | air | asphere |
| 12 | 6.607556872 | 1.619 | 1.565 / 58 | element 6, asphere |
| 13 | -8.409463856 | 0.394 | air | asphere |
| 14 | 3.83757219 | 1.019 | 1.661 / 20.4 | element 7, asphere |
| 15 | 2.253344506 | 1 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.57 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.6278073 | -2.277545E-03 | 3.499184E-04 | -1.496999E-04 | 9.252342E-06 |
| 3 | 2.422853 | 7.714782E-03 | -1.673913E-03 | 1.374335E-04 | -3.529139E-06 |
| 4 | -50 | 1.06999E-02 | -3.241157E-03 | 5.235262E-04 | -2.873804E-05 |
| 5 | -0.2416442 | -5.854856E-03 | -5.99018E-04 | 1.160841E-04 | -2.377753E-05 |
| 6 | 50 | -1.103981E-03 | -1.460194E-03 | 4.174309E-05 | -5.79214E-06 |
| 7 | -5.501439 | -5.635361E-04 | -1.425749E-03 | 2.739654E-04 | -1.732215E-05 |
| 8 | 18.74949 | -4.83925E-03 | -5.018527E-04 | 1.967143E-04 | -1.928177E-05 |
| 9 | -1.124814 | -3.193301E-03 | 6.42462E-05 | -4.316656E-05 | 5.574504E-06 |
| 10 | -2.981247 | -9.718612E-04 | -4.115455E-04 | 7.135491E-05 | -2.371378E-06 |
| 11 | -2.761212 | -3.752995E-03 | 3.724618E-05 | -2.318903E-06 | 3.585883E-07 |
| 12 | -26.00249 | 2.223097E-03 | -2.156421E-04 | 6.000492E-06 | -3.580586E-07 |
| 13 | -27.02717 | 3.888841E-03 | -3.851072E-04 | 1.250473E-05 | -2.844868E-07 |
| 14 | -7.505083 | -4.715531E-03 | -7.175988E-04 | 6.002176E-05 | -1.409635E-06 |
| 15 | -3.145962 | -6.07834E-03 | 2.343833E-04 | -4.569162E-06 | 3.170213E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1644 | mm | 0.0247 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.382 | mm | 0.0511 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.66 | mm | 0.0693 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -21.841 | mm | 0.175 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.767 | mm | 0.0541 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.367 | mm | 0.107 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.793 | mm | 0.0543 | printed | TABLE-US-00014 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -11.021 | mm | 0.0882 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
- **Doubtful value** `f_element3` (calculated -22.0326): printed -21.841 vs -22.033 from the data;
  matches n about 1.667 instead of the printed 1.661.

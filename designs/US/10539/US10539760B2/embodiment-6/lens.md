# Wide-angle lens, 7 elements, 2.96 mm, f/1.87

- lens: US10539760B2/embodiment-6
- source: US10539760B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 1.87
- half_field_deg: 62
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 7 elements and 12 aspheric surfaces. The focal length
is 2.96 mm at f/1.87, with a half field of 62 degrees.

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
- Half field: 62.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -118.814 | 0.737 | 1.545 / 56.1 | element 1, asphere |
| 2 | 2.349 | 1.657 | air | asphere |
| 3 | -36.143 | 1.283 | 1.639 / 23.5 | element 2, asphere |
| 4 | 5.513 | 0.09 | air | asphere |
| 5 | 5.501 | 1.942 | 1.66 / 20.4 | element 3, asphere |
| 6 | -9.829 | 0.065 | air | asphere |
| 7 | infinity | 0.169 | air | stop |
| 8 | 2.537 | 1.59 | 1.544 / 56 | element 4, asphere |
| 9 | -7.965 | 0.02 | 1.485 / 53.2 | element 5, asphere |
| 10 | -5.027 | 0.602 | 1.639 / 23.5 | element 6, asphere |
| 11 | 6.412 | 1.209 | air | asphere |
| 12 | 7.77 | 1.702 | 1.534 / 55.9 | element 7, asphere |
| 13 | -4.784 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 2.448 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 32.814 | 1.2622E-04 | 1.804E-04 | -1.2907E-05 | 0 | 0 |
| 2 | -0.00064179 | -1.1513E-02 | 3.0621E-03 | -3.349E-04 | 0 | 0 |
| 3 | 8.0305 | -2.8141E-02 | 6.6355E-03 | -1.7051E-03 | 3.0612E-04 | -2.8241E-05 |
| 4 | -2.3267 | -2.9287E-02 | 7.0167E-03 | -1.7674E-03 | 3.1544E-04 | -2.9139E-05 |
| 5 | 0.027962 | 2.2999E-05 | -1.1158E-05 | -5.3831E-05 | 0 | 0 |
| 6 | 1.2783 | -1.5066E-04 | -1.583E-05 | -4.7666E-05 | 0 | 0 |
| 8 | -0.15199 | -7.6174E-04 | -1.066E-02 | 5.6135E-03 | -1.2646E-03 | 9.158E-05 |
| 9 | 10.558 | -4.2555E-02 | 8.522E-03 | -2.0833E-03 | 1.1067E-03 | -1.1908E-04 |
| 10 | 3.7637 | 9.3977E-03 | -6.9213E-03 | -1.1304E-03 | 1.0555E-03 | -7.649E-05 |
| 11 | -44.122 | 3.9076E-02 | -1.308E-02 | 3.791E-03 | -7.5305E-04 | 6.7132E-05 |
| 12 | -1.5863 | 8.3544E-03 | -3.297E-03 | 1.328E-03 | -2.5982E-04 | 1.6297E-05 |
| 13 | -2.2949 | 1.7254E-02 | -7.217E-03 | 2.1782E-03 | -3.1059E-04 | 1.539E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.22 | mm | 0.0338 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.4 | mm | 0.0592 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.74 | mm | 0.0299 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.32 | mm | 0.0346 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 5.82 | mm | 0.0466 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

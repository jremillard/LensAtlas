# Wide-angle lens, 8 elements, 2.947 mm, f/1.2

- lens: US10228544B2/embodiment-4
- source: US10228544B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.947
- f_number: 1.2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 8 elements and 16 aspheric surfaces. The focal length is 2.947 mm at
f/1.2, with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.6520124 | 9.026 | 1.544 / 55.96 | element 1, asphere |
| 2 | 12.85947493 | 11.278 | air | asphere |
| 3 | -37.58975527 | 3.029 | 1.544 / 55.96 | element 2, asphere |
| 4 | 11.45743033 | 4.042 | air | asphere |
| 5 | 247.4872552 | 31.485 | 1.632 / 22.57 | element 3, asphere |
| 6 | -42.54033317 | 8.607 | air | asphere |
| 7 | infinity | 0.89 | air | stop |
| 8 | 35.30658554 | 3.852 | 1.544 / 55.96 | element 4, asphere |
| 9 | -13.87865763 | 0.163 | air | asphere |
| 10 | 14.72738122 | 6.04 | 1.544 / 55.96 | element 5, asphere |
| 11 | -23.25736171 | 0.153 | air | asphere |
| 12 | -19.80915149 | 5.952 | 1.661 / 20.4 | element 6, asphere |
| 13 | 6.929625558 | 1.812 | air | asphere |
| 14 | 10.62188524 | 2.794 | 1.544 / 55.96 | element 7, asphere |
| 15 | -15.6161778 | 0.05 | air | asphere |
| 16 | 14.46197761 | 2.45 | 1.544 / 55.96 | element 8, asphere |
| 17 | 104.7433214 | 1 | air | asphere |
| 18 | infinity | 0.3 | 1.517 / 64.2 |  |
| 19 | infinity | 0.707 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.01593063 | 3.935129E-07 | 1.434603E-11 | -1.081835E-13 | -1.026609E-16 |
| 2 | -0.04744277 | -4.442156E-05 | -2.587461E-07 | 2.026097E-09 | -7.462679E-12 |
| 3 | -0.1805585 | 1.993685E-05 | -1.811665E-08 | -6.771981E-10 | 3.234072E-12 |
| 4 | -0.02894556 | -8.723825E-05 | -6.306283E-07 | -3.927516E-09 | 7.341719E-12 |
| 5 | 50 | -7.856272E-06 | 2.046222E-07 | -2.568776E-09 | 1.995625E-12 |
| 6 | 2.242388 | 8.867021E-05 | 8.520515E-08 | -3.079563E-09 | 9.624623E-12 |
| 8 | 0.04276565 | 1.056803E-04 | -2.724374E-07 | -2.6821E-09 | 5.182198E-11 |
| 9 | -0.04925714 | 1.628151E-04 | -1.372988E-07 | -2.485102E-09 | 6.263814E-11 |
| 10 | -0.1418408 | -1.849211E-05 | -1.674442E-07 | 2.382914E-09 | 1.092929E-11 |
| 11 | -0.200967 | -4.221994E-05 | -8.504455E-07 | -6.444595E-09 | 3.863881E-10 |
| 12 | -3.466895 | -2.327015E-05 | -7.009103E-07 | -2.246409E-08 | 5.032919E-10 |
| 13 | -0.8928102 | -2.639329E-04 | 1.279884E-05 | 2.378874E-08 | 1.388638E-09 |
| 14 | -1.662759 | -7.318238E-05 | 1.508903E-06 | 1.325312E-07 | 4.990633E-09 |
| 15 | -13.99119 | 3.522805E-04 | 6.107416E-07 | 6.39265E-08 | 7.967132E-09 |
| 16 | -10.5679 | -1.001933E-04 | 3.448691E-06 | 2.056321E-08 | -7.472591E-09 |
| 17 | 39.6302 | -4.384214E-04 | -9.822635E-06 | -1.175943E-07 | 3.435989E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9473 | mm | 0.0118 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -27.0754 | mm | 0.217 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.7456 | mm | 0.126 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 59.4981 | mm | 0.476 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 18.773 | mm | 0.15 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.5048 | mm | 0.14 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.06951 | mm | 0.0566 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 12.0357 | mm | 0.0963 | printed | TABLE-US-00011 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 30.451 | mm | 0.244 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element6` (calculated -7.13462): printed -7.06951 is the value at the 555 nm
  reference wavelength; the table's d-line index gives -7.135.

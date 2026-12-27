# Camera lens, 6 elements, 3.855 mm

- lens: US9389397B2/embodiment-5
- source: US9389397B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.855
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 6 aspheric surfaces. The focal length is 3.855 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.21243 | air | stop |
| 2 | 2.35405 | 0.358984 | 1.565 / 58 | element 1 |
| 3 | 9.38053 | 0.347616 | air |  |
| 4 | -3.01987 | 0.275724 | 1.514 / 56.8 | element 2 |
| 5 | -3.30736 | 0.076238 | air |  |
| 6 | 4.29953 | 0.287822 | 1.65 / 21.4 | element 3 |
| 7 | 3.55801 | 0.51693 | air |  |
| 8 | 127.0298 | 0.583653 | 1.514 / 56.8 | element 4, asphere |
| 9 | 3.65301 | 0.152718 | air | asphere |
| 10 | 3.48632 | 1.230082 | 1.565 / 58 | element 5, asphere |
| 11 | -1.4478 | 0.576011 | air | asphere |
| 12 | -2.79063 | 0.402746 | 1.553 / 34.02 | element 6, asphere |
| 13 | 2.42439 | 0.4 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.367653 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | 49 | -2.34028E-02 | 6.50638E-03 | 9.23617E-04 | -6.36186E-04 | -1.14897E-05 | -4.90373E-05 |
| 9 | -51 | -3.92451E-02 | -4.21034E-04 | 2.23932E-03 | -1.23239E-03 | 4.29228E-06 | -1.46198E-06 |
| 10 | -42.048747 | -3.34677E-02 | -7.52133E-04 | -6.50117E-05 | -4.05581E-07 | -2.37251E-05 | 2.44094E-06 |
| 11 | -2.750934 | -5.37902E-03 | -4.698E-03 | 5.35571E-04 | 1.32568E-04 | 5.42951E-08 | 1.85764E-09 |
| 12 | -0.999059 | -8.7247E-03 | 3.30683E-03 | 3.28421E-04 | -1.60032E-01 | 0 | 0 |
| 13 | -10.034385 | -1.3908E-02 | 7.04084E-04 | 4.0757E-05 | -7.95963E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85491 | mm | 0.0154 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.44424 | mm | 0.0436 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -37.1906 | mm | 0.298 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.30576 | mm | 0.0584 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.9838 | mm | 0.0159 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.27169 | mm | 0.0182 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.

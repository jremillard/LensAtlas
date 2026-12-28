# Infrared lens, 6 elements, 3.01 mm, f/1.7

- lens: US12800881B2/embodiment-8
- source: US12800881B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.01
- f_number: 1.7
- half_field_deg: 58
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system
comprising six lenses, image capturing unit and electronic device". It has 6 elements and 12
aspheric surfaces. The focal length is 3.01 mm at f/1.7, with a half field of 58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.1858 | 0.947 | 1.535 / 56 | element 1, asphere |
| 2 | 14.0764 | 2.517 | air | asphere |
| 3 | infinity | 0.088 | air | stop |
| 4 | 29.8248 | 1.154 | 1.526 / 56 | element 2, asphere |
| 5 | -4.364 | 0.05 | air | asphere |
| 6 | -6.9881 | 0.566 | 1.616 / 23.5 | element 3, asphere |
| 7 | 22.004 | 0.346 | air | asphere |
| 8 | 8.0568 | 2.311 | 1.54 / 44.8 | element 4, asphere |
| 9 | 6.31 | 0.077 | air | asphere |
| 10 | 3.7288 | 2.7 | 1.526 / 56 | element 5, asphere |
| 11 | -2.7486 | -1.384 | air | asphere |
| 12 | infinity | 1.434 | air |  |
| 13 | 2.8781 | 1.127 | 1.616 / 23.5 | element 6, asphere |
| 14 | 1.7632 | 2.588 | air | asphere |
| 15 | infinity | 0.4 | 1.508 / 64.2 |  |
| 16 | infinity | 0.079 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.575787 | 3.60085E-02 | -6.08205E-03 | 8.9766E-04 | -9.14054E-05 | 5.99164E-06 | -2.25252E-07 | 3.69336E-09 |
| 2 | -90 | 4.56332E-02 | -4.19E-03 | 6.35538E-04 | -1.24005E-04 | 4.52412E-05 | -5.40241E-06 | 0 |
| 4 | 0.250869 | 2.17666E-03 | -3.70914E-03 | 1.51877E-03 | -9.22258E-04 | 0 | 0 | 0 |
| 5 | -1.00088 | -1.0698E-02 | -4.14333E-03 | -3.88842E-03 | 1.62035E-03 | -2.18813E-04 | 0 | 0 |
| 6 | -17.7555 | -3.40695E-02 | 6.26392E-03 | -5.16279E-03 | 1.39133E-03 | -6.26227E-05 | 0 | 0 |
| 7 | 85.0069 | -3.06702E-02 | 1.34539E-02 | -3.16434E-03 | 4.12366E-04 | -2.34653E-05 | 0 | 0 |
| 8 | 2.57203 | -2.00201E-02 | 6.30447E-03 | -1.04634E-03 | 8.10918E-05 | -2.32749E-06 | 0 | 0 |
| 9 | 2.32846 | -9.10238E-02 | 2.55689E-02 | -5.13374E-03 | 7.02883E-04 | -6.18293E-05 | 3.02731E-06 | -6.10144E-08 |
| 10 | -0.97424 | -7.68392E-02 | 2.21235E-02 | -4.15033E-03 | 5.21105E-04 | -4.18726E-05 | 1.9091E-06 | -3.69503E-08 |
| 11 | -0.52138 | 2.23451E-02 | -3.22079E-03 | 4.51889E-04 | -4.78593E-05 | 4.03873E-06 | -2.17866E-07 | 5.18858E-09 |
| 13 | -1.20439 | -1.42887E-02 | 4.17349E-03 | -1.02974E-03 | 1.52991E-04 | -1.43259E-05 | 7.69339E-07 | -1.79783E-08 |
| 14 | -3.90767 | 8.78305E-04 | 8.30734E-04 | -2.73542E-04 | 3.24196E-05 | -1.90469E-06 | 5.11725E-08 | -4.6964E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.01 | mm | 0.012 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.96 | mm | 0.0557 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.33 | mm | 0.0586 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.55 | mm | 0.0684 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -100.55 | mm | 0.804 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.02 | mm | 0.0962 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.

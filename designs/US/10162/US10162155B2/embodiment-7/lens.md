# Wide-angle lens, 5 elements, 3.009 mm, f/1.8

- lens: US10162155B2/embodiment-7
- source: US10162155B2
- example: Embodiment 7, TABLE-US-00029 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.009
- f_number: 1.8
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.009 mm at
f/1.8, with a half field of 52.5 degrees.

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
- Half field: 52.5045 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.69533306 | 0.712 | 1.642 / 22.46 | element 1, asphere |
| 2 | 100 | 0.578 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 25.68121481 | 0.791 | 1.545 / 55.96 | element 2, asphere |
| 5 | -5.08716211 | 0.1 | air | asphere |
| 6 | -17.02538193 | 0.35 | 1.642 / 22.46 | element 3, asphere |
| 7 | -20.0426352 | 0.326 | air | asphere |
| 8 | -2.848441952 | 1.061 | 1.545 / 55.96 | element 4, asphere |
| 9 | -1.074559475 | 0.1 | air | asphere |
| 10 | 1.473564711 | 0.54 | 1.584 / 29.88 | element 5, asphere |
| 11 | 0.793155956 | 0.742 | air | asphere |
| 12 | infinity | 0.345 | 1.517 / 64.13 |  |
| 13 | infinity | 0.555 | air |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 13.95787 | 2.361321E-02 | -5.661743E-03 | 3.202971E-03 | -8.907254E-04 | 9.917216E-05 | 1.032509E-05 | -2.017144E-06 |
| 2 | -0.0001994715 | 5.284856E-02 | -2.792602E-02 | 2.728407E-02 | -1.953211E-02 | 9.057631E-03 | -2.226264E-03 | 2.160483E-04 |
| 4 | -90 | -2.265473E-02 | -1.307003E-03 | -5.359273E-02 | 1.930448E-01 | -6.892629E-01 | 1.085981E+00 | -6.84611E-01 |
| 5 | -0.7032157 | -1.169338E-01 | -1.297674E-01 | -9.952518E-02 | 9.402954E-01 | -1.583713E+00 | 1.109863E+00 | -2.956733E-01 |
| 6 | -45.61629 | -8.607593E-02 | -3.117657E-01 | 9.250254E-02 | 7.270685E-01 | -1.171021E+00 | 6.872266E-01 | -1.382585E-01 |
| 7 | -3.233924 | 6.256008E-02 | -2.639595E-01 | 2.574602E-01 | -1.032195E-01 | -6.65896E-03 | 1.399929E-02 | -2.197087E-03 |
| 8 | -51.09143 | -4.888517E-02 | 1.423626E-01 | -2.650241E-01 | 2.486936E-01 | -1.237965E-01 | 3.094808E-02 | -3.039515E-03 |
| 9 | -1.484877 | 1.180281E-01 | -2.093647E-01 | 2.135643E-01 | -1.515244E-01 | 6.91682E-02 | -1.858878E-02 | 2.816882E-03 |
| 10 | -5.345592 | 1.547402E-02 | -8.847576E-02 | 6.026843E-02 | -2.417538E-02 | 6.45846E-03 | -1.170735E-03 | 1.370524E-04 |
| 11 | -3.006373 | -3.07154E-02 | -1.715672E-02 | 1.574408E-02 | -6.073437E-03 | 1.373025E-03 | -1.936912E-04 | 1.672098E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 3.563326E-05 | -1.358171E-05 |
| 9 | -2.254766E-04 | 7.798246E-06 |
| 10 | -9.181748E-06 | 2.637471E-07 |
| 11 | -8.055999E-07 | 1.6532E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.0088 | mm | 0.012 | printed | TABLE-US-00029 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 24.423 | mm | 0.195 | printed | TABLE-US-00029 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.844 | mm | 0.0628 | printed | TABLE-US-00029 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -182.97 | mm | 1.46 | printed | TABLE-US-00029 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.608 | mm | 0.0209 | printed | TABLE-US-00029 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.141 | mm | 0.0331 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element1` (calculated 24.638), `f_element3` (calculated -184.528): printed
  focal lengths are computed at the 555 nm reference wavelength; the table's low-Abbe index is a
  d-line value.

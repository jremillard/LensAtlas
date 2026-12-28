# Infrared lens, 5 elements, 0.62 mm, f/1.79

- lens: US11194126B2/embodiment-4
- source: US11194126B2
- example: Embodiment 4, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.62
- f_number: 1.79
- half_field_deg: 57.5
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5
elements and 10 aspheric surfaces. The focal length is 0.62 mm at f/1.79, with a half field of 57.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.862 | 0.351 | 1.631 / 21.3 | element 1, asphere |
| 2 | 1.154 | 1.216 | air | asphere |
| 3 | 1.163 | 0.308 | 1.641 / 19.5 | element 2, asphere |
| 4 | 0.989 | 0.211 | air | asphere |
| 5 | infinity | 0.143 | air | stop |
| 6 | 2.219 | 0.765 | 1.535 / 56 | element 3, asphere |
| 7 | -0.529 | 0.02 | air | asphere |
| 8 | 0.745 | 0.2 | 1.641 / 19.5 | element 4, asphere |
| 9 | 0.511 | 0.332 | air | asphere |
| 10 | 2.143 | 0.553 | 1.567 / 28.2 | element 5, asphere |
| 11 | 1.831 | 0.221 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 55.87 | 2.5847E-02 | -3.8685E-03 | 4.7948E-04 | -1.8089E-05 | -4.5986E-07 | 0 | 0 |
| 2 | -2.3253 | 4.0296E-03 | -7.6994E-03 | 1.7496E-03 | -1.6697E-04 | 5.9688E-06 | 0 | 0 |
| 3 | -8.9408 | 3.7876E-02 | -1.44E+00 | 4.9836E+00 | -8.0387E+00 | 5.013E+00 | 0 | 0 |
| 4 | -0.51335 | -2.5223E-01 | 3.8499E+00 | -4.8742E+00 | 1.0992E+01 | 0 | 0 | 0 |
| 6 | -21.981 | -3.2925E-02 | 8.0594E-02 | -3.4908E-01 | -1.4673E-01 | 3.5327E-01 | 0 | 0 |
| 7 | -0.90191 | 1.9331E-01 | -6.6642E-03 | -2.4362E+00 | 6.8626E+00 | -6.4605E+00 | 0 | 0 |
| 8 | -5.9772 | -3.0013E-02 | -8.7705E-01 | 1.7281E+00 | -4.6036E+00 | 6.2652E+00 | -2.7298E+00 | 0 |
| 9 | -3.5127 | -2.1029E-01 | 2.7146E-01 | -1.0522E+00 | 8.2068E-01 | 1.7667E-01 | -2.1883E-01 | -2.2208E-01 |
| 10 | 1.3772 | -2.3673E-01 | 3.8384E-01 | 1.974E-01 | -8.7111E-01 | 3.4971E-01 | 3.5914E-01 | 8.9232E-01 |
| 11 | 1.0766 | -1.0591E+00 | 5.179E-01 | 2.9257E+00 | -7.3576E+00 | 7.9494E+00 | -4.2436E+00 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.62 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.93 | mm | 0.0154 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -33.47 | mm | 0.268 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.88 | mm | 0.00704 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -61.77 | mm | 0.494 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.

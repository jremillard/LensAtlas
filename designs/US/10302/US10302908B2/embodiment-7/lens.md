# Wide-angle lens, 6 elements, 3.305 mm, f/2.8

- lens: US10302908B2/embodiment-7
- source: US10302908B2
- example: Embodiment 7, TABLE-US-00023 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.305
- f_number: 2.8
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical image
capturing system". It has 6 elements and 10 aspheric surfaces. The focal length is 3.305 mm at
f/2.8, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.003 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.74016 | 0.3 | 1.48749 / 70.45 | element 1 |
| 2 | 1.58421 | 0.758298 | air |  |
| 3 | 2.93118 | 0.596215 | 1.65 / 21.4 | element 2, asphere |
| 4 | 3.88041 | 0.338622 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 37.19416 | 1.596196 | 1.565 / 58 | element 3, asphere |
| 7 | -1.75851 | 0.05 | air | asphere |
| 8 | -1.71372 | 0.3 | 1.65 / 21.4 | element 4, asphere |
| 9 | -3.22275 | 0.05 | air | asphere |
| 10 | -15.9959 | 1.692983 | 1.565 / 58 | element 5, asphere |
| 11 | -2.47812 | 3.080278 | air | asphere |
| 12 | -5.10993 | 0.537409 | 1.65 / 21.4 | element 6, asphere |
| 13 | -25.2301 | 0.45 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | -0.00453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 4.261434 | 2.23578E-02 | 4.41321E-03 | -2.42884E-03 | 2.09726E-03 |
| 4 | 14.321146 | 3.9378E-02 | -5.11123E-03 | 6.97801E-03 | -1.04622E-03 |
| 6 | 50 | 3.81084E-03 | 5.26948E-03 | 1.86455E-04 | -9.27648E-04 |
| 7 | -0.054048 | -9.16627E-03 | 1.89108E-03 | 5.88858E-04 | 5.19168E-04 |
| 8 | -0.305679 | -8.03831E-03 | 6.92978E-04 | 8.67368E-04 | 4.81945E-04 |
| 9 | -1.141414 | 7.04405E-03 | 1.87945E-04 | 2.19901E-04 | -5.79582E-06 |
| 10 | -50 | 3.77482E-03 | 6.53841E-04 | -2.00729E-05 | -2.33137E-06 |
| 11 | -0.658394 | 1.73384E-03 | 2.74758E-04 | 5.10262E-06 | 1.51492E-05 |
| 12 | 1.219597 | -3.35769E-03 | -3.42151E-04 | -3.68568E-05 | -4.20823E-06 |
| 13 | 50 | -2.36695E-03 | -3.78363E-04 | -7.03267E-06 | 3.66849E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.30527 | mm | 0.0132 | printed | TABLE-US-00023 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.1417 | mm | 0.0331 | printed | TABLE-US-00023 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.6407 | mm | 0.117 | printed | TABLE-US-00023 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.00715 | mm | 0.0241 | printed | TABLE-US-00023 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.06091 | mm | 0.0485 | printed | TABLE-US-00023 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.94958 | mm | 0.0396 | printed | TABLE-US-00023 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.88061 | mm | 0.079 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated 14.7781), `f_element6` (calculated -9.96283): patent
  computes focal lengths at its 555 nm reference wavelength; the table's indices are d-line (about
  1% for high-dispersion elements).

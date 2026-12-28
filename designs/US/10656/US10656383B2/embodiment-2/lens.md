# Wide-angle lens, 6 elements, 2.73 mm, f/1.8

- lens: US10656383B2/embodiment-2
- source: US10656383B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.73
- f_number: 1.8
- half_field_deg: 48.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.73 mm at f/1.8, with a half field of 48.1 degrees.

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
- Half field: 48.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.965 | 0.335 | 1.545 / 56 | element 1, asphere |
| 2 | -3.293 | 0.03 | air | asphere |
| 3 | 1.739 | 0.364 | 1.584 / 28.2 | element 2, asphere |
| 4 | 2.103 | 0.179 | air | asphere |
| 5 | infinity | 0.069 | air | stop |
| 6 | -36.832 | 0.817 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.597 | 0.242 | air | asphere |
| 8 | -2.484 | 0.302 | 1.66 / 20.4 | element 4, asphere |
| 9 | -40.059 | 0.248 | air | asphere |
| 10 | -8.482 | 1.172 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.899 | 0.038 | air | asphere |
| 12 | 3.193 | 0.675 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.772 | 0.68 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.244 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -27.135 | 1.1654E-01 | -8.3571E-02 | 5.71E-02 | -2.3403E-02 | 5.2354E-03 | -5.0977E-04 | 0 |
| 2 | -49.547 | 9.4912E-02 | -7.7272E-02 | 8.2441E-02 | -5.3583E-02 | 1.6955E-02 | -2.0899E-03 | 0 |
| 3 | -1.1055 | -7.5265E-02 | -7.8085E-02 | 2.9768E-01 | -3.9979E-01 | 2.4109E-01 | -4.4463E-02 | 0 |
| 4 | -2.7397 | -1.2872E-01 | 3.0995E-01 | -6.2521E-01 | 1.6073E+00 | -2.7079E+00 | 2.1199E+00 | 0 |
| 6 | -77.996 | -6.8293E-02 | 2.9485E-01 | -1.8574E+00 | 5.2818E+00 | -7.7505E+00 | 4.2103E+00 | 0 |
| 7 | -0.60856 | -1.3257E-01 | -7.7731E-02 | 1.4341E-01 | 9.98E-02 | -9.0812E-01 | 1.1726E+00 | -5.1471E-01 |
| 8 | 2.9366 | -3.5257E-01 | 2.1316E-01 | -1.5847E-01 | 6.8116E-02 | 3.4357E-01 | -3.5701E-01 | 1.0063E-01 |
| 9 | -64.51 | -2.1647E-01 | 1.5882E-01 | -1.7236E-01 | 1.3976E-01 | -2.4488E-02 | -1.4613E-02 | 4.8101E-03 |
| 10 | 4.1392 | 4.6435E-02 | -6.2337E-03 | -8.9147E-02 | 9.7653E-02 | -4.2594E-02 | 8.6987E-03 | -6.9424E-04 |
| 11 | -3.7243 | -1.3119E-01 | 1.3223E-01 | -8.7036E-02 | 3.0869E-02 | -4.7603E-03 | 2.5173E-04 | -4.3033E-06 |
| 12 | -6.5754 | -8.7826E-02 | 4.0483E-02 | -3.4784E-02 | 1.9022E-02 | -5.4488E-03 | 7.7545E-04 | -4.3258E-05 |
| 13 | -4.0572 | -3.6895E-02 | 7.2213E-03 | -1.1731E-03 | 1.6084E-04 | -1.9497E-05 | 1.5164E-06 | -4.856E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.0109 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -85.27 | mm | 0.682 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.57 | mm | 0.101 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.03 | mm | 0.0322 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.75 | mm | 0.014 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.08 | mm | 0.0166 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.

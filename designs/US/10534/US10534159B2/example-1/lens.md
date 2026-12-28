# Wide-angle lens, 5 elements, 3.46 mm, f/2

- lens: US10534159B2/example-1
- source: US10534159B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.46
- f_number: 2
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 12
aspheric surfaces. The focal length is 3.46 mm at f/2, with a half field of 45 degrees.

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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0892 | air | stop |
| 2 | 2.5275 | 0.7037 | 1.544 / 55.86 | element 1, asphere |
| 3 | -7.8271 | 0.0306 | air | asphere |
| 4 | 8.6825 | 0.22 | 1.65 / 21.54 | element 2, asphere |
| 5 | 3.9874 | 0.3606 | air | asphere |
| 6 | 5.2535 | 0.331 | 1.65 / 21.54 | element 3, asphere |
| 7 | 4.4075 | 0.1666 | air | asphere |
| 8 | -2.8941 | 0.7096 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.1305 | 0.02 | air | asphere |
| 10 | infinity | 0.32 | 1.65 / 21.54 | asphere |
| 11 | infinity | 0.0872 | air | asphere |
| 12 | 3.0336 | 0.5987 | 1.535 / 55.66 | element 5, asphere |
| 13 | 1.0235 | 0.3101 | air | asphere |
| 14 | infinity | 0.21 | 1.535 / 55.66 |  |
| 15 | infinity | 0.7565 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.148802 | -2.887821E-02 | 3.026424E-02 | -1.374101E-01 | 1.377095E-01 | -7.015731E-02 | 0 | 0 |
| 3 | 0 | -2.733741E-01 | 7.796026E-01 | -1.538486E+00 | 1.412076E+00 | -5.16088E-01 | 0 | 0 |
| 4 | 0 | -2.889923E-01 | 9.249086E-01 | -1.554286E+00 | 8.326769E-01 | 3.955885E-01 | -4.87462E-01 | 0 |
| 5 | -47.06963 | -6.086739E-02 | 1.908483E-01 | -2.840034E-01 | -7.892814E-02 | 2.289272E-01 | -1.157822E-01 | 0 |
| 6 | -12.74885 | -2.007774E-01 | -1.717906E-01 | 5.950494E-01 | -1.06591E+00 | 9.954069E-01 | -5.359733E-01 | 1.535226E-01 |
| 7 | 0 | -8.179784E-02 | -3.213358E-01 | 6.395106E-01 | -7.332953E-01 | 4.98725E-01 | -1.689457E-01 | 2.386488E-02 |
| 8 | 2.344877 | 1.593138E-01 | -2.97116E-01 | 3.381519E-01 | -1.539021E-01 | 3.868724E-02 | -1.303166E-02 | 3.246073E-03 |
| 9 | -3.337037 | -1.137373E-01 | 6.022854E-02 | -7.478688E-02 | 1.264111E-01 | -6.792372E-02 | 1.304963E-02 | -5.857932E-04 |
| 10 | 0 | 1.142899E-01 | -1.856793E-01 | 1.028382E-01 | -3.061701E-02 | 2.041302E-03 | 1.247246E-03 | -2.256971E-04 |
| 11 | 0 | 2.03206E-01 | -2.708022E-01 | 1.547547E-01 | -5.15852E-02 | 1.038296E-02 | -1.169341E-03 | 5.64433E-05 |
| 12 | 0.1040152 | -1.580853E-01 | 1.057566E-02 | 1.965436E-02 | -7.828849E-03 | 1.33344E-03 | -1.112773E-04 | 3.724387E-06 |
| 13 | -4.825857 | -9.62545E-02 | 3.561953E-02 | -7.67282E-03 | 7.510134E-04 | -1.266426E-07 | -5.698958E-06 | 3.187182E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.46 | mm | 0.0138 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.0 deg | 3.43 | mm | 0.0686 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

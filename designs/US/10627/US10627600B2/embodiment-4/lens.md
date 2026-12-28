# Miniature camera lens, 7 elements, 3.72 mm, f/1.72

- lens: US10627600B2/embodiment-4
- source: US10627600B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.72
- f_number: 1.72
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 3.72 mm at f/1.72, with a half field of 43 degrees.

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
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.86 | 0.455 | 1.545 / 56.1 | element 1, asphere |
| 2 | 4.067 | 0.144 | air | asphere |
| 3 | infinity | 0.309 | air | stop |
| 4 | -78.951 | 0.409 | 1.544 / 56 | element 2, asphere |
| 5 | -3.728 | 0.03 | air | asphere |
| 6 | -100 | 0.23 | 1.669 / 19.5 | element 3, asphere |
| 7 | 4.279 | 0.165 | air | asphere |
| 8 | 13.816 | 0.491 | 1.614 / 26 | element 4, asphere |
| 9 | 11.516 | 0.2 | air | asphere |
| 10 | -4.101 | 0.678 | 1.566 / 37.4 | element 5, asphere |
| 11 | -0.969 | 0.03 | air | asphere |
| 12 | -11.832 | 0.35 | 1.669 / 19.5 | element 6, asphere |
| 13 | 5.4 | 0.325 | air | asphere |
| 14 | 1.925 | 0.378 | 1.614 / 26 | element 7, asphere |
| 15 | 0.995 | 0.5 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.489 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.12289 | 1.9452E-03 | 4.5121E-02 | -7.966E-02 | 7.8005E-02 | -2.9564E-02 | 0 | 0 |
| 2 | -0.17357 | 6.2243E-03 | -7.9051E-03 | 1.0876E-02 | -1.4904E-02 | 0 | 0 | 0 |
| 4 | 99 | -5.798E-02 | -1.3992E-02 | -2.8824E-02 | 3.7719E-03 | 0 | 0 | 0 |
| 5 | -34.109 | -1.3235E-01 | 4.1737E-02 | -1.5017E-01 | 1.5458E-01 | -5.6156E-02 | 0 | 0 |
| 6 | 99 | -8.9857E-02 | 7.0665E-02 | -3.2274E-01 | 3.2685E-01 | -1.3014E-01 | 0 | 0 |
| 7 | -3.4271 | -9.088E-02 | 1.2419E-01 | -2.3732E-01 | 2.1223E-01 | -9.1107E-02 | 1.4866E-02 | 0 |
| 8 | 65.46 | -1.336E-01 | 1.2139E-01 | -2.2842E-01 | 2.3991E-01 | -1.1136E-01 | 1.9007E-02 | 0 |
| 9 | 0.56212 | -2.0397E-01 | 3.7126E-01 | -4.4066E-01 | 2.4625E-01 | -7.2057E-02 | 9.4795E-03 | 0 |
| 10 | 3.029 | -3.5373E-01 | 8.711E-01 | -9.1286E-01 | 4.7568E-01 | -1.3271E-01 | 2.0072E-02 | -1.3798E-03 |
| 11 | -1.6154 | 1.397E-01 | -2.1006E-01 | 2.1537E-01 | -1.6348E-01 | 7.5968E-02 | -1.7995E-02 | 1.6704E-03 |
| 12 | 32.334 | 3.914E-01 | -4.3109E-01 | 2.3682E-01 | -7.8214E-02 | 1.4065E-02 | -1.0967E-03 | 1.0334E-05 |
| 13 | -99 | 2.5115E-01 | -3.1383E-01 | 1.7443E-01 | -6.0013E-02 | 1.2618E-02 | -1.4463E-03 | 6.8492E-05 |
| 14 | -2.1794 | -2.2668E-01 | 2.9149E-02 | 1.5336E-02 | -5.9986E-03 | 9.0849E-04 | -6.6823E-05 | 1.99E-06 |
| 15 | -3.7719 | -1.5299E-01 | 5.9206E-02 | -1.1599E-02 | 1.1259E-03 | -3.867E-05 | -1.294E-06 | 9.2048E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.86 | mm | 0.0469 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.18 | mm | 0.0574 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.13 | mm | 0.049 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -122.68 | mm | 0.981 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.08 | mm | 0.0166 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.97 | mm | 0.0318 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

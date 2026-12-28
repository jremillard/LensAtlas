# Miniature camera lens, 5 elements, 4.693 mm, f/1.6

- lens: US9823442B2/embodiment-4
- source: US9823442B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.693
- f_number: 1.6
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.693 mm at
f/1.6, with a half field of 38 degrees.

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
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.486 | air | stop |
| 2 | 2.77468258 | 0.562 | 1.565 / 58 | element 1, asphere |
| 3 | 13.2288045 | 0.555 | air | asphere |
| 4 | -3.624081739 | 0.2 | 1.607 / 26.6 | element 2, asphere |
| 5 | -7.747446898 | 0.278 | air | asphere |
| 6 | 4.108174199 | 0.595 | 1.65 / 21.4 | element 3, asphere |
| 7 | 4.131698742 | 0.313 | air | asphere |
| 8 | -8.775550267 | 2.361 | 1.565 / 58 | element 4, asphere |
| 9 | -1.172863664 | 0.05 | air | asphere |
| 10 | 5.08338981 | 0.763 | 1.583 / 30.2 | element 5, asphere |
| 11 | 1.101583121 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.13 |  |
| 13 | infinity | 1.001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.044495 | 1.770618E-02 | 2.575118E-03 | 1.929772E-04 | 3.220052E-04 | -1.527726E-04 | 5.581547E-05 |
| 3 | 29.05047 | 4.564485E-03 | 2.435101E-03 | -1.285928E-03 | 1.219966E-03 | -7.199035E-04 | 1.598148E-04 |
| 4 | -17.08743 | 1.166388E-02 | 3.070658E-04 | -4.2114E-04 | -1.984925E-03 | 4.581141E-04 | 1.179239E-04 |
| 5 | -16.51166 | -6.869575E-03 | 1.304048E-02 | -8.471562E-03 | 5.265577E-04 | 1.687305E-04 | 7.135839E-05 |
| 6 | -23.30927 | -6.312049E-02 | -4.046285E-03 | -3.825268E-03 | -1.534905E-03 | 1.681472E-03 | -7.375863E-04 |
| 7 | -6.449644 | -2.428319E-02 | -5.32032E-03 | 2.448948E-03 | -3.191621E-04 | -8.157777E-05 | 1.814033E-05 |
| 8 | -28.49979 | 1.049285E-02 | 5.551861E-04 | -9.034002E-04 | 3.141751E-05 | 5.079803E-05 | -5.842088E-06 |
| 9 | -3.617599 | -3.229665E-02 | 3.705616E-03 | -7.369997E-05 | -8.168491E-05 | 3.098931E-06 | 1.928792E-06 |
| 10 | 2.081337 | -3.172029E-02 | 1.494229E-03 | -3.600019E-05 | -5.232115E-05 | 1.005404E-05 | -6.284767E-07 |
| 11 | -4.943757 | -1.279284E-02 | 8.096052E-04 | -7.565641E-05 | -1.183852E-06 | 5.770465E-07 | -2.453599E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.69318 | mm | 0.0188 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.077 | mm | 0.0486 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.351 | mm | 0.0908 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 100 | mm | 0.8 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.147 | mm | 0.0172 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.581 | mm | 0.0206 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 101.247): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.

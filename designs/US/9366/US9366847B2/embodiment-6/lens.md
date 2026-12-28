# Miniature camera lens, 7 elements, 5.56 mm, f/2.02

- lens: US9366847B2/embodiment-6
- source: US9366847B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.56
- f_number: 2.02
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces.
The focal length is 5.56 mm at f/2.02, with a half field of 35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.45 | air | stop |
| 2 | 2.403 | 0.684 | 1.542 / 62.9 | element 1, asphere |
| 3 | 26.1 | 0.055 | air | asphere |
| 4 | -27.412 | 0.348 | 1.634 / 23.8 | element 2, asphere |
| 5 | -114.348 | 0.063 | air | asphere |
| 6 | 2.97 | 0.26 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.129 | 0.715 | air | asphere |
| 8 | -50.003 | 1.602 | 1.535 / 55.7 | element 4, asphere |
| 9 | -2.047 | 0.054 | air | asphere |
| 10 | -1.767 | 0.347 | 1.639 / 23.5 | element 5, asphere |
| 11 | -2.235 | 0.401 | air | asphere |
| 12 | -14.883 | 0.686 | 1.544 / 55.9 | element 6, asphere |
| 13 | -49.65 | 0.381 | air | asphere |
| 14 | 12.788 | 0.5 | 1.535 / 55.7 | element 7, asphere |
| 15 | 1.949 | 0.5 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1813 | 1.2132E-02 | 3.0374E-03 | -6.5296E-04 | 1.8544E-04 | 4.0026E-04 | -2.3397E-04 | 4.81E-05 |
| 3 | 5 | -1.8007E-02 | 3.1016E-02 | -2.0414E-02 | 4.7545E-03 | 3.5216E-03 | -2.8093E-03 | 5.9364E-04 |
| 4 | -20 | 1.7602E-02 | 1.5857E-02 | -1.9551E-02 | 9.9894E-03 | -9.0284E-04 | -1.173E-03 | 3.6515E-04 |
| 5 | -1 | 4.0614E-02 | -1.5376E-02 | 4.755E-03 | -4.5014E-03 | 5.3073E-03 | -2.5802E-03 | 4.8E-04 |
| 6 | -1.4393 | -7.6971E-02 | 3.0306E-02 | -2.2009E-02 | 1.3608E-02 | -5.0663E-03 | 1.3619E-03 | -2.7647E-04 |
| 7 | -3.2512 | -5.5979E-02 | 3.5605E-02 | -1.8492E-02 | 7.088E-03 | -3.2849E-04 | -1.734E-04 | -3.2043E-05 |
| 8 | -1 | -1.9923E-02 | 9.9231E-03 | -2.2781E-02 | 2.3805E-02 | -1.5228E-02 | 5.1929E-03 | -6.7214E-04 |
| 9 | -2.1713 | 5.8113E-02 | -6.9149E-02 | 2.9768E-02 | -7.9752E-03 | 1.431E-03 | -1.832E-04 | 1.507E-05 |
| 10 | -1.2168 | 1.7429E-01 | -1.2763E-01 | 5.7755E-02 | -1.7052E-02 | 3.2518E-03 | -3.5057E-04 | 1.4724E-05 |
| 11 | -4.9363 | 9.5272E-02 | -7.4941E-02 | 3.5033E-02 | -1.0742E-02 | 2.1626E-03 | -2.5246E-04 | 1.2558E-05 |
| 12 | -9.9342 | 7.5893E-02 | -7.4416E-02 | 3.4393E-02 | -1.1119E-02 | 2.2788E-03 | -2.6134E-04 | 1.2819E-05 |
| 13 | -20 | 1.4884E-02 | -2.2606E-02 | 6.9648E-03 | -1.0599E-03 | 9.2994E-05 | -4.7387E-06 | 1.1372E-07 |
| 14 | -10 | -1.4877E-01 | 4.34E-02 | -5.6536E-03 | 3.5101E-04 | -5.3341E-06 | -4.52E-07 | 1.705E-08 |
| 15 | -7.3715 | -6.1044E-02 | 1.8517E-02 | -3.199E-03 | 3.3505E-04 | -2.2349E-05 | 8.9583E-07 | -1.6354E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.56 | mm | 0.0222 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.83 | mm | 0.0386 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -56.96 | mm | 0.456 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.49 | mm | 0.108 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.94 | mm | 0.0315 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.61 | mm | 0.149 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -39.33 | mm | 0.315 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.37 | mm | 0.035 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

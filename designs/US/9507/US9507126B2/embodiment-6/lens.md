# Miniature camera lens, 6 elements, 4.14 mm, f/1.6

- lens: US9507126B2/embodiment-6
- source: US9507126B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.14
- f_number: 1.6
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.14 mm at f/1.6, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.426 | air | stop |
| 2 | 2.037 | 0.788 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.177 | 0.13 | air | asphere |
| 4 | 2.953 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.926 | 0.356 | air | asphere |
| 6 | 5.425 | 0.801 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.686 | 0.223 | air | asphere |
| 8 | -1.211 | 0.405 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.013 | 0.05 | air | asphere |
| 10 | 1.856 | 0.531 | 1.544 / 55.9 | element 5, asphere |
| 11 | 5.951 | 0.509 | air | asphere |
| 12 | 3.209 | 0.368 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.429 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.392 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.43673 | -6.3654E-03 | -1.4976E-02 | 3.7799E-02 | -5.1151E-02 | 3.0701E-02 | -7.6086E-03 | 0 |
| 3 | -82.003 | -9.8283E-02 | 1.6562E-01 | -1.6904E-01 | 9.4078E-02 | -3.1593E-02 | 4.4419E-03 | 0 |
| 4 | -61.939 | -9.1635E-02 | 6.1979E-02 | 4.8808E-02 | -1.0683E-01 | 6.0641E-02 | -1.1772E-02 | 0 |
| 5 | -27.192 | 1.1617E-01 | -3.1879E-01 | 5.7737E-01 | -5.5052E-01 | 2.6645E-01 | -4.9708E-02 | 0 |
| 6 | -85.234 | -6.3146E-04 | -4.6621E-02 | 7.9843E-04 | 4.8951E-02 | -5.9686E-02 | 2.1061E-02 | 0 |
| 7 | -8.9837 | -2.6394E-02 | -3.5742E-02 | -4.6971E-02 | 7.6497E-02 | -3.7164E-02 | 6.863E-03 | -3.306E-04 |
| 8 | -1.072 | 2.2887E-01 | -3.228E-01 | 2.3993E-01 | -7.6319E-02 | 7.8181E-03 | 3.4769E-04 | 0 |
| 9 | -7.8423 | -6.3708E-02 | -4.8315E-02 | 8.4326E-02 | -4.2018E-02 | 9.242E-03 | -6.4952E-04 | 0 |
| 10 | -4.3488 | -5.5826E-03 | -4.0364E-02 | 1.9484E-02 | -5.8383E-03 | 1.3587E-04 | 1.389E-04 | 0 |
| 11 | -37.048 | 1.2716E-01 | -1.5096E-01 | 7.9437E-02 | -2.6545E-02 | 4.7864E-03 | -3.426E-04 | 0 |
| 12 | -0.53596 | -2.4043E-01 | 4.4554E-02 | 1.1472E-02 | -8.4966E-03 | 2.3123E-03 | -3.0687E-04 | 1.5788E-05 |
| 13 | -0.92705 | -2.8723E-01 | 1.3317E-01 | -4.9817E-02 | 1.3359E-02 | -2.2304E-03 | 2.0215E-04 | -7.538E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.14 | mm | 0.0166 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.96 | mm | 0.0397 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.54 | mm | 0.0763 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.75 | mm | 0.038 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.92 | mm | 0.0474 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.74 | mm | 0.0379 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.11 | mm | 0.0409 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

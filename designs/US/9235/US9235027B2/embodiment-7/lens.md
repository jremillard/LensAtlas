# Miniature camera lens, 6 elements, 3.8 mm, f/2.02

- lens: US9235027B2/embodiment-7
- source: US9235027B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.02
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.8 mm at f/2.02, with a
half field of 36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.291 | air | stop |
| 2 | 1.616 | 0.55 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.649 | 0.067 | air | asphere |
| 4 | 2.772 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.668 | 0.461 | air | asphere |
| 6 | 7.809 | 0.529 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.507 | 0.302 | air | asphere |
| 8 | -0.827 | 0.358 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.262 | 0.041 | air | asphere |
| 10 | 1.658 | 0.473 | 1.544 / 55.9 | element 5, asphere |
| 11 | 9.654 | 0.426 | air | asphere |
| 12 | -3.352 | 0.32 | 1.535 / 55.7 | element 6, asphere |
| 13 | 3.928 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.409 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0055943 | 3.5013E-03 | 2.859E-02 | -4.8569E-02 | 6.1069E-02 | -2.4085E-02 | -2.0081E-03 | -7.2161E-04 |
| 3 | 38.697 | -1.4714E-01 | 3.2662E-01 | -3.8461E-01 | 2.3175E-01 | -8.4495E-02 | 5.8276E-04 | -2.5055E-12 |
| 4 | -35.152 | -8.7427E-02 | 1.8547E-01 | -1.6093E-01 | 2.6845E-02 | -1.4517E-02 | 7.9532E-04 | 2.5328E-12 |
| 5 | -4.4929 | -5.1879E-02 | 1.9665E-01 | -1.3097E-01 | 2.107E-02 | 1.6532E-02 | 1.0536E-03 | -2.4416E-12 |
| 6 | 9.3059 | -6.657E-02 | 3.8801E-02 | -8.7581E-02 | 8.8762E-02 | -3.825E-02 | 3.0155E-02 | -1.3338E-02 |
| 7 | 4.4692 | -2.4916E-02 | 5.5848E-02 | -1.2462E-01 | 1.4026E-01 | -6.7935E-02 | 1.5111E-02 | 0 |
| 8 | -3.3321 | -6.5614E-03 | 3.1351E-02 | 1.2693E-02 | -6.2387E-03 | -6.8004E-04 | -1.3015E-03 | -1.9784E-12 |
| 9 | -0.96014 | 9.4395E-02 | -2.1274E-02 | 2.3279E-02 | -5.9469E-03 | -3.0378E-04 | 3.4636E-05 | 0 |
| 10 | -11.431 | 3.5907E-02 | -6.5872E-02 | 2.5934E-02 | -1.2987E-02 | 3.4613E-03 | -1.3197E-04 | -3.7644E-05 |
| 11 | -5.1531 | 9.1006E-02 | -7.6079E-02 | 1.8706E-02 | -2.664E-03 | 2.8876E-04 | -3.2701E-05 | 3.1002E-06 |
| 12 | 0.26634 | -5.2779E-03 | 2.2766E-03 | 1.3013E-03 | -1.662E-04 | -1.7372E-06 | 5.6165E-07 | 0 |
| 13 | 0.74718 | -1.2031E-01 | 6.4678E-02 | -3.4778E-02 | 1.1895E-02 | -2.3095E-03 | 2.3505E-04 | -9.7414E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.65 | mm | 0.0292 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.18 | mm | 0.0574 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.52 | mm | 0.0362 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.52 | mm | 0.0442 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.6 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.33 | mm | 0.0266 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

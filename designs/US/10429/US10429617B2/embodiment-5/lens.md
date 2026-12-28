# Wide-angle lens, 7 elements, 1.946 mm, f/1.6

- lens: US10429617B2/embodiment-5
- source: US10429617B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.946
- f_number: 1.6
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 1.946 mm at
f/1.6, with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.11669021 | 10.52 | 1.544 / 55.96 | element 1, asphere |
| 2 | 2.996782255 | 22.036 | air | asphere |
| 3 | -27.470082 | 15.46 | 1.643 / 22.47 | element 2, asphere |
| 4 | -13.55356119 | 4.439 | air | asphere |
| 5 | infinity | 0.201 | air | stop |
| 6 | 9.700890815 | 2.939 | 1.535 / 56.27 | element 3, asphere |
| 7 | -6.272801427 | 0.571 | air | asphere |
| 8 | -8.328325349 | 0.754 | 1.643 / 22.47 | element 4, asphere |
| 9 | 8.301904277 | 0.282 | air | asphere |
| 10 | 14.35062563 | 2.617 | 1.544 / 55.96 | element 5, asphere |
| 11 | -5.325968663 | 0.209 | air | asphere |
| 12 | -93.13918811 | 2.407 | 1.544 / 55.96 | element 6, asphere |
| 13 | -5.337686817 | 0.212 | air | asphere |
| 14 | -6.715889361 | 0.674 | 1.643 / 22.47 | element 7, asphere |
| 15 | 123.3131021 | 1.69 | air | asphere |
| 16 | infinity | 1.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.653 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.97943 | 4.039217E-06 | -7.581391E-09 | 3.767506E-12 | -5.381842E-16 | 0 | 0 |
| 2 | -0.9039588 | -8.423909E-04 | 1.906965E-05 | -2.540042E-07 | 1.240046E-09 | -1.022898E-15 | -4.220392E-25 |
| 3 | 0 | -3.251898E-05 | 6.980441E-08 | 8.673362E-10 | 4.653024E-12 | -5.162291E-14 | -5.198991E-23 |
| 4 | -1.255837 | 1.802094E-04 | -1.849792E-06 | 1.922355E-08 | -6.989719E-11 | 1.040584E-13 | -4.519855E-25 |
| 6 | 0 | -1.512598E-04 | -1.583704E-04 | 8.660024E-06 | -2.180796E-06 | -1.922407E-18 | -3.749962E-25 |
| 7 | 0 | 1.542011E-04 | -3.789516E-04 | 2.188677E-05 | -1.073298E-06 | -4.541726E-18 | -3.748273E-25 |
| 8 | 0 | -3.222794E-03 | -2.007473E-04 | 2.810565E-05 | -3.598468E-07 | 4.492257E-19 | -3.750441E-25 |
| 9 | 0 | -3.237022E-03 | 1.257302E-04 | -4.01111E-06 | -9.718075E-08 | 2.519247E-18 | -3.747147E-25 |
| 10 | 0 | -3.860107E-04 | -8.683372E-06 | 9.981464E-07 | -9.176555E-08 | -1.526479E-18 | -3.750304E-25 |
| 11 | 0 | 1.568167E-03 | 6.40039E-06 | 2.63664E-06 | 1.648502E-07 | -2.749622E-17 | -3.750941E-25 |
| 12 | 0 | -1.527398E-04 | -1.288686E-04 | 5.310242E-06 | -7.00104E-08 | 2.52213E-17 | -3.749005E-25 |
| 13 | 0 | 1.511842E-03 | 2.639496E-06 | -1.236299E-07 | 7.598682E-08 | -2.851015E-17 | -3.754816E-25 |
| 14 | 0 | 1.510367E-03 | 4.840919E-05 | -6.096971E-07 | -1.457904E-08 | 1.080894E-17 | -3.730912E-25 |
| 15 | 0 | -1.342388E-04 | 2.045603E-06 | -1.180844E-07 | -7.765985E-09 | 8.534476E-18 | -3.792771E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9455 | mm | 0.00778 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.875 | mm | 0.079 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 28.754 | mm | 0.23 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.59 | mm | 0.0607 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.307 | mm | 0.0505 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.468 | mm | 0.0597 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.275 | mm | 0.0822 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -9.814 | mm | 0.0785 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Image height 6 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element2` (calculated 28.9996): patent's element focal lengths are at 555
  nm, the table index is at the d line (about 1% difference).
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.

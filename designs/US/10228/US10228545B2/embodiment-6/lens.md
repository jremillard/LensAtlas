# Miniature camera lens, 6 elements, 8.484 mm, f/1.6

- lens: US10228545B2/embodiment-6
- source: US10228545B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.484
- f_number: 1.6
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 8.484 mm at
f/1.6, with a half field of 30 degrees.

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
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.14 | air | stop |
| 2 | 3.65012266 | 1.555 | 1.565 / 58 | element 1, asphere |
| 3 | 20.8685381 | 0.05 | air | asphere |
| 4 | 4.187246655 | 0.314 | 1.661 / 20.4 | element 2, asphere |
| 5 | 2.934673446 | 1.024 | air | asphere |
| 6 | 3.097601987 | 0.357 | 1.583 / 30.3 | element 3, asphere |
| 7 | 2.701048347 | 0.759 | air | asphere |
| 8 | 18.46630343 | 0.78 | 1.565 / 54.5 | element 4, asphere |
| 9 | -31.31064968 | 0.899 | air | asphere |
| 10 | 35.88825509 | 1.185 | 1.583 / 30.3 | element 5, asphere |
| 11 | -2.520242812 | 0.271 | air | asphere |
| 12 | -4.737986871 | 0.636 | 1.583 / 30.3 | element 6, asphere |
| 13 | 3.469274969 | 0.1 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.13 |  |
| 15 | infinity | 1.862 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.2627795 | -7.197317E-04 | -7.786464E-05 | -3.625656E-06 | -5.344655E-07 |
| 3 | 16.85975 | -4.342074E-03 | 6.59982E-04 | -4.612327E-05 | 1.557856E-06 |
| 4 | -0.4423364 | -1.328783E-02 | 1.007775E-03 | 7.625855E-05 | -1.457463E-05 |
| 5 | 0.07873066 | -1.305343E-02 | 7.594177E-04 | 1.064036E-04 | -1.518416E-05 |
| 6 | -1.04976 | -2.033504E-02 | 3.01657E-04 | -4.751432E-05 | 7.277399E-06 |
| 7 | -0.8428185 | -2.165834E-02 | 3.452344E-04 | 1.888038E-05 | -1.473635E-05 |
| 8 | -32.351 | -3.681099E-03 | 2.360723E-04 | 7.02418E-05 | -2.333447E-05 |
| 9 | 28.14408 | -9.456561E-03 | -1.040218E-04 | 7.485772E-05 | -6.300304E-06 |
| 10 | 20.20456 | -1.819474E-03 | -4.662746E-04 | -1.543991E-04 | 6.640547E-07 |
| 11 | -7.79083 | 4.635777E-03 | -1.158083E-03 | -7.048656E-05 | 5.35699E-06 |
| 12 | -23.1718 | -1.203673E-02 | -1.080866E-03 | 2.407731E-04 | -1.39121E-05 |
| 13 | -16.02265 | -1.205329E-02 | 7.056621E-04 | -2.963804E-05 | 1.359608E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.484 | mm | 0.0339 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.558 | mm | 0.0605 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.352 | mm | 0.131 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -53.936 | mm | 0.431 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.607 | mm | 0.165 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.062 | mm | 0.0325 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.32 | mm | 0.0266 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -16.4864): printed -16.352 is the value at the 555 nm
  reference wavelength; the table's d-line index gives -16.486.

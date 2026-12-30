# Miniature camera lens, 6 elements, 3.413 mm, f/1.8

- lens: US9411131B2/embodiment-2
- source: US9411131B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.413
- f_number: 1.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.413 mm at
f/1.8, with a half field of 35 degrees.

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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.50963 | 0.568964 | 1.565 / 58 | element 1, asphere |
| 2 | -3.51561 | 0.05 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 2.01607 | 0.3 | 1.583 / 30.2 | element 2, asphere |
| 5 | 1.54652 | 0.398957 | air | asphere |
| 6 | -3.99377 | 0.3 | 1.607 / 26.6 | element 3, asphere |
| 7 | 8.52472 | 0.08416 | air | asphere |
| 8 | 2.95353 | 0.538632 | 1.565 / 58 | element 4, asphere |
| 9 | 9.03169 | 0.349315 | air | asphere |
| 10 | -3.25208 | 0.600074 | 1.565 / 58 | element 5, asphere |
| 11 | -0.90371 | 0.230119 | air | asphere |
| 12 | 2.22779 | 0.338893 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.7936 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.350082 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 7.663653 | -2.69435E-02 | -1.52293E-02 | -9.33469E-04 | 5.79014E-04 | 0 | 0 |
| 2 | -18.580645 | 3.06526E-03 | -1.8668E-02 | 5.31079E-03 | 4.28617E-04 | 0 | 0 |
| 4 | -6.91172 | 1.56971E-02 | 3.35863E-02 | -1.69494E-02 | 9.55222E-03 | 0 | 0 |
| 5 | -6.557115 | -5.93648E-02 | -3.64655E-02 | -4.61949E-03 | -9.96357E-03 | 0 | 0 |
| 6 | 4.636087 | 9.00158E-03 | -1.25058E-01 | 1.83735E-02 | 7.59744E-03 | 0 | 0 |
| 7 | 45.250384 | 4.37443E-03 | 1.33138E-02 | 7.68141E-04 | -2.4254E-03 | 0 | 0 |
| 8 | -20.811197 | -1.72116E-02 | 1.47639E-02 | 6.20169E-03 | -4.60705E-03 | 0 | 0 |
| 9 | 4.997597 | -2.58806E-02 | -5.85526E-03 | -6.59853E-04 | 1.35483E-04 | 0 | 0 |
| 10 | -14.64254 | 3.03415E-02 | -1.91324E-03 | -5.44524E-03 | 7.18489E-04 | 6.03771E-04 | -4.19498E-04 |
| 11 | -3.544772 | -5.26438E-02 | 2.21232E-02 | 3.04269E-03 | 2.56288E-04 | 1.91385E-04 | -2.08806E-04 |
| 12 | -5.585119 | -7.68392E-02 | 1.00661E-02 | 9.26237E-04 | -7.84977E-04 | 1.95598E-04 | -1.66487E-05 |
| 13 | -4.296935 | -6.14201E-02 | 1.41296E-02 | -3.65526E-03 | 1.61755E-04 | 4.75423E-05 | -4.80748E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4127 | mm | 0.0137 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.588 | mm | 0.0287 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.894 | mm | 0.119 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.44 | mm | 0.0355 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.527 | mm | 0.0602 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.028 | mm | 0.0162 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.511 | mm | 0.0201 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 35 deg | 2.3914 | mm | 0.0478 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 8, 10, 11
  are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 2.57032): the printed height is that without distortion.

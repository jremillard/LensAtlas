# Camera lens, 10 elements, 1 mm, f/1.46

- lens: US9081166B2/embodiment-4
- source: US9081166B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.46
- half_field_deg: 14.17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 10 elements and 5 aspheric
surfaces. The focal length is 1 mm at f/1.46, with a half field of 14.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.1729 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5763 | 0.1603 | 1.713 / 53.9 | element 1 |
| 2 | 4.0248 | 0.0024 | air |  |
| 3 | 0.7508 | 0.0959 | 1.713 / 53.9 | element 2 |
| 4 | -15.904 | 0.023 | 1.76182 / 26.6 | element 3 |
| 5 | 0.5845 | 0.0202 | air |  |
| 6 | 0.7124 | 0.017 | 1.69384 / 53.1 | element 4, asphere |
| 7 | 0.9065 | 0.0303 | air |  |
| 8 | 1.2714 | 0.0182 | 1.48749 / 70.4 | element 5 |
| 9 | 0.4086 | 0.1698 | air |  |
| 10 | infinity | 0.0623 | air | stop |
| 11 | 0.7752 | 0.0469 | 1.59349 / 67 | element 6 |
| 12 | -1.7151 | 0.0181 | air |  |
| 13 | -2.4585 | 0.0146 | 1.61035 / 57.9 | element 7, asphere |
| 14 | 0.4602 | 0.0747 | air | asphere |
| 15 | 0.4001 | 0.1529 | 1.48749 / 70.4 | element 8 |
| 16 | 0.4697 | 0.0173 | air |  |
| 17 | 0.6144 | 0.176 | 1.8208 / 42.7 | element 9, asphere |
| 18 | -0.854 | 0.0714 | air | asphere |
| 19 | -0.3446 | 0.0146 | 1.76182 / 26.6 | element 10 |
| 20 | -1.7652 | 0.136073 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | -1.54943E+00 | 8.20887E+00 | -7.0566E+02 | 1.71375E+04 | -2.02551E+05 | 9.29483E+05 |
| 13 | 0 | 1.37811E+00 | 1.79304E+02 | -1.36859E+04 | 3.9981E+05 | -4.15966E+06 | 0 |
| 14 | 0 | 1.19153E-01 | 2.39605E+02 | -1.94738E+04 | 6.34597E+05 | -7.33098E+06 | 0 |
| 17 | 0 | -5.12323E-02 | -7.94354E+01 | 3.69661E+03 | -8.12533E+04 | 6.49584E+05 | 0 |
| 18 | 0 | -1.20989E+00 | -1.16894E+02 | 3.99049E+03 | -7.74948E+04 | 5.72833E+05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0003 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.13607 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

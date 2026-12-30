# Zoom lens, 12 elements, 6.942 to 19.616 mm, f/3.72 to 4.7

- lens: US8040613B2/example-3-lens-table-5
- source: US8040613B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.942 to 19.616
- f_number: 3.72 to 4.7
- half_field_deg: 31.91 to 11.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
forming an image of an object". It has 12 elements and 5 aspheric surfaces. The focal length is
6.942 to 19.616 mm at f/3.72 to 4.7, with a half field of 31.91 to 11.46 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d17 | d20 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.94219 | 3.72462 | 31.9122 | 0.80029 | 6.16453 | 4.46935 | 5.74098 | 1.35702 | 0.599371 |
| 2 | 11.99998 | 3.54119 | 18.6254 | 6.50054 | 1.00015 | 3.93342 | 3.17603 | 3.92202 | 0.599548 |
| 3 | 19.61565 | 4.70216 | 11.464 | 10.23412 | 1.00015 | 0.19991 | 1.39988 | 5.69816 | 0.599453 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.8189 | 0.8 | 2.000694 / 25.46 | element 1 |
| 2 | 8.5437 | 1.8 | air |  |
| 3 | infinity | 7.4 | 2.000694 / 25.46 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 15.5104 | 2.2 | 1.76802 / 49.23 | element 2, asphere |
| 6 | -24.4098 | d6 | air | asphere |
| 7 | -19.9912 | 0.6 | 1.755 / 52.32 | element 3 |
| 8 | 8.9271 | 0.71 | air |  |
| 9 | -61.6899 | 0.6 | 1.755 / 52.32 | element 4 |
| 10 | 6.7805 | 1.35 | 2.000694 / 25.46 | element 5 |
| 11 | 29.6842 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 8.149 | 2.5 | 1.58313 / 59.46 | element 6, asphere |
| 14 | -12.5528 | 0.2 | air | asphere |
| 15 | 8.7443 | 2.5 | 1.568829 / 56.04 | element 7 |
| 16 | -13.0122 | 0.6 | 1.903658 / 31.31 | element 8 |
| 17 | 8.5865 | d17 | air |  |
| 18 | 10.5303 | 2.7 | 1.59201 / 67.05 | element 9, asphere |
| 19 | -6.9399 | 0.6 | 2.000694 / 25.46 | element 10 |
| 20 | -11.7369 | d20 | air |  |
| 21 | -7.9336 | 0.6 | 2.000694 / 25.46 | element 11 |
| 22 | 8.0501 | 2.3 | 1.945944 / 17.98 | element 12 |
| 23 | -19.7207 | 0.5528 | air |  |
| 24 | infinity | 0.65 | 1.54437 / 70.51 |  |
| 25 | infinity | 1.5 | air |  |
| 26 | infinity | 0.5 | 1.516798 / 64.19 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -5.7434E-05 | -5.5788E-07 | 1.1629E-08 |
| 6 | 0 | -6.7666E-05 | -1.33E-07 | 6.9285E-09 |
| 13 | 0 | -2.4404E-04 | -7.4662E-06 | -4.1953E-08 |
| 14 | 0 | 1.8635E-04 | -7.211E-06 | 0 |
| 18 | -0.0849 | -5.4107E-05 | -8.4565E-06 | 2.7453E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.94219 | mm | 0.0278 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59998 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 11.99998 | mm | 0.048 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59998 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 19.61565 | mm | 0.0785 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59998 | mm | 0.00981 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- This is Example 5 of the patent (Table 5). The folder has the name of an earlier example.

# Miniature camera lens, 5 elements, 3.77 mm, f/2.22

- lens: US8867150B2/example-6
- source: US8867150B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: 2.22
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.77 mm at f/2.22.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.137 | 0.65 | 1.5447 / 56.2 | element 1, asphere |
| 2 | -11.447 | 0.02 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | 3.283 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.559 | 0.36 | air | asphere |
| 6 | 5.478 | 0.53 | 1.5447 / 56.2 | element 3, asphere |
| 7 | 24.978 | 0.41 | air | asphere |
| 8 | -5.121 | 0.73 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -0.971 | 0.09 | air | asphere |
| 10 | -28.553 | 0.62 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 1.05 | 0.71 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.289727 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.22165 | -1.0859E-02 | 8.9456E-03 | -2.9297E-02 | 2.608E-02 | -1.1593E-02 | -1.2157E-03 |
| 2 | 40.843 | -2.7912E-02 | 1.6894E-01 | -3.4707E-01 | 3.8769E-01 | -2.6521E-01 | 7.7919E-02 |
| 4 | -27.317 | -5.7059E-02 | 2.7224E-01 | -3.9357E-01 | 2.2796E-01 | -4.1411E-02 | -5.1043E-04 |
| 5 | -5.5483 | -1.1223E-02 | 1.5228E-01 | -1.3814E-01 | 3.3879E-02 | -3.595E-02 | 3.8885E-02 |
| 6 | 22.326 | -9.9043E-02 | -1.625E-02 | 9.8872E-02 | -1.3905E-01 | 1.2398E-01 | -4.9538E-02 |
| 7 | 14.241 | -6.1996E-02 | 9.1952E-03 | -3.5324E-02 | 2.0952E-02 | 7.1321E-03 | -2.7123E-03 |
| 8 | 9.5938 | 1.4278E-02 | 7.4193E-03 | -1.292E-02 | -2.7437E-03 | 4.5354E-03 | -5.7718E-04 |
| 9 | -4.0406 | -7.3266E-02 | 4.93E-02 | -4.0822E-03 | 1.4848E-05 | -9.0735E-04 | 1.8854E-04 |
| 10 | -4732.3 | -1.1085E-01 | 3.6082E-02 | -7.8109E-04 | -1.2033E-03 | 1.8676E-04 | -8.2517E-06 |
| 11 | -7.0991 | -6.5281E-02 | 1.9294E-02 | -4.4638E-03 | 5.37E-04 | -2.4007E-05 | 2.6075E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.29 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Image height 2.872 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.

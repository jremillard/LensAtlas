# Wide-angle lens, 4 elements, 2.551 mm, f/2.72

- lens: US8351135B2/example-3
- source: US8351135B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.551
- f_number: 2.72
- half_field_deg: 50.86
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.551 mm at f/2.72, with a half field of
50.86 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 170.1 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.076 | 1.297 | 1.8081 / 46.6 | element 1, asphere |
| 2 | -3.108 | 1.279 | air | asphere |
| 3 | infinity | 0.6 | air | stop |
| 4 | 3.529 | 1.595 | 1.5362 / 56 | element 2, asphere |
| 5 | -0.706 | 0.105 | air | asphere |
| 6 | -0.524 | 0.56 | 1.855 / 23.8 | element 3, asphere |
| 7 | -1.07 | 0.081 | air | asphere |
| 8 | 1.357 | 0.702 | 1.5362 / 56 | element 4, asphere |
| 9 | 1.098 | 0.896 | air | asphere |
| 10 | infinity | 0.3 | 1.5182 / 64.1 |  |
| 11 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.5976389 | 6.515514E-03 | 1.940366E-02 | -3.750844E-03 | -2.049205E-03 | 6.342451E-04 | 1.961016E-04 | -9.791369E-05 |
| 2 | -2.150732 | 4.487906E-03 | 1.546417E-02 | -4.112519E-03 | -3.532227E-03 | 1.867663E-03 | -1.137111E-04 | -9.387633E-05 |
| 4 | 6.333006 | 3.576652E-02 | -1.952367E-01 | 2.862393E-01 | -9.141328E-02 | -3.753221E-01 | 1.382558E-01 | 7.175269E-01 |
| 5 | -5.157875 | -5.500253E-02 | -8.022932E-02 | 1.53598E-04 | 2.489363E-02 | 8.501281E-03 | -6.799298E-03 | -3.519663E-02 |
| 6 | -3.552472 | -2.2516E-02 | -3.868244E-01 | 1.18877E+00 | -1.912875E+00 | 2.01405E+00 | -1.262641E+00 | 4.092488E-01 |
| 7 | -4.905066 | 7.372289E-02 | -5.667327E-01 | 1.593437E+00 | -2.881075E+00 | 3.357531E+00 | -2.279496E+00 | 8.226709E-01 |
| 8 | -5.216663 | 7.745489E-02 | -2.169783E-01 | 4.144734E-01 | -7.842109E-01 | 8.6088E-01 | -5.128579E-01 | 1.582304E-01 |
| 9 | -2.696644 | 2.063397E-02 | -1.137505E-01 | 6.477051E-02 | -2.824968E-02 | 1.229271E-02 | 2.207477E-03 | -3.144311E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 1.062992E-05 | -5.459797E-08 | -1.189039E-08 | 3.3261E-10 | 3.501438E-09 | 0 | 0 |
| 2 | 1.869564E-05 | -1.878029E-07 | -2.190991E-07 | -6.935085E-08 | 2.875859E-08 | 0 | 0 |
| 4 | -7.016249E-01 | -4.993116E-02 | 1.65413E-01 | 8.674815E-02 | -6.808787E-02 | 0 | 0 |
| 5 | 4.387174E-02 | -2.228239E-03 | -9.531295E-03 | -7.889636E-03 | 5.857978E-03 | 0 | 0 |
| 6 | -5.178931E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | -1.222019E-01 | -1.356333E-05 | -5.782159E-05 | -1.378932E-04 | 2.638972E-05 | -7.420946E-05 | -4.152517E-05 |
| 8 | -1.99275E-02 | -1.227937E-04 | 1.042292E-05 | 3.001079E-05 | -2.094183E-06 | 3.376326E-06 | 5.800035E-07 |
| 9 | 3.406526E-04 | -5.129692E-04 | 3.264965E-04 | -4.249934E-05 | 6.885887E-05 | -2.970756E-05 | -8.761259E-06 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | 1.209091E-05 | 1.974608E-05 | 1.417138E-05 | -7.593927E-06 |
| 8 | -9.780357E-08 | -5.43722E-06 | 3.639254E-06 | -6.307744E-07 |
| 9 | 7.072636E-06 | -2.733851E-06 | 9.148677E-07 | -1.279907E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.551 | mm | 0.0102 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, aspheric
  terms, object distance, wavelength.
- The object distance is not printed; 170.1 mm from surface 1 gives the printed magnification
  0.01500. The printed K is 1 + the usual conic constant.

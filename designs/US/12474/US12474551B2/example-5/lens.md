# Camera lens, 11 elements, 18.546 mm, f/3.6

- lens: US12474551B2/example-5
- source: US12474551B2
- example: Example 5, TABLE-US-00017 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.546
- f_number: 3.6
- half_field_deg: 36.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 6 aspheric surfaces. The focal length is 18.546 mm at f/3.6, with a half field of
36.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.36022 | 2.085 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 9.25197 | 3.669 | air | asphere |
| 3 | -31.59484 | 0.81 | 1.56888 / 62.96 | element 2 |
| 4 | 537.92734 | 2.488 | air |  |
| 5 | 35.16951 | 1.796 | 1.963 / 24.11 | element 3 |
| 6 | -111.0553 | 3.475 | air |  |
| 7 | infinity | 3.814 | air | stop |
| 8 | 19.51556 | 4.204 | 1.51633 / 64.14 | element 4 |
| 9 | -13.21528 | 0.5 | air |  |
| 10 | -11.67052 | 1 | 1.85 / 27.03 | element 5 |
| 11 | 17.61845 | 4.578 | 1.497 / 81.54 | element 6 |
| 12 | -15.80445 | 0.1 | air |  |
| 13 | 44.51838 | 4.048 | 1.8061 / 40.73 | element 7, asphere |
| 14 | -16.61682 | 1.5 | air | asphere |
| 15 | -634.97462 | 1.864 | 1.98613 / 16.48 | element 8 |
| 16 | -29.4164 | 0.5 | air |  |
| 17 | -35.53399 | 1.127 | 1.8061 / 40.73 | element 9, asphere |
| 18 | 14.7698 | 7.214 | air | asphere |
| 19 | -191.61712 | 4.325 | 1.497 / 81.54 | element 10 |
| 20 | -18.47225 | 1 | 1.98613 / 16.48 | element 11 |
| 21 | -28.18261 | 10.931 | air |  |
| 22 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 23 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.9544681E-04 | 0 | -9.2654555E-06 | 0 | 1.7592619E-07 | 0 | -2.202474E-09 |
| 2 | 0 | 4.893496E-04 | 0 | -8.8510431E-06 | 0 | 2.7708674E-08 | 0 | 6.0815122E-09 |
| 13 | 0 | -7.0986494E-05 | 0 | -2.7591792E-07 | 0 | -3.3583786E-09 | 0 | -1.2020311E-10 |
| 14 | 0 | 1.7879423E-06 | 0 | -4.9857969E-07 | 0 | 3.9476877E-09 | 0 | -3.6346674E-10 |
| 17 | 0 | -2.9889273E-05 | -4.1423837E-06 | 8.3705208E-07 | 2.9406761E-08 | -1.9545191E-08 | -2.7305015E-10 | 7.1340952E-11 |
| 18 | 0 | -2.9558928E-05 | 1.2884952E-05 | -2.4143702E-06 | 9.1245793E-08 | 6.836064E-09 | 4.3848372E-10 | 1.4327101E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.53208E-11 | 0 | -3.6137738E-14 | 0 | -8.6045621E-17 | 0 |
| 2 | 0 | -1.6321256E-10 | 0 | 1.459372E-12 | 0 | -8.7845997E-16 | 0 |
| 13 | 0 | -5.6545202E-13 | 0 | 1.8204328E-14 | 0 | -8.7032799E-16 | 0 |
| 14 | 0 | 7.6186077E-12 | 0 | -1.1614156E-13 | 0 | 3.6599854E-16 | 0 |
| 17 | 1.5362577E-11 | 1.1329865E-12 | 4.4955673E-13 | -1.3958743E-14 | -6.1242045E-15 | -4.0735887E-16 | -2.6127285E-16 |
| 18 | -2.5892224E-11 | -9.9038189E-13 | 6.7974942E-13 | 1.3686358E-14 | -1.1092248E-14 | 5.1274988E-16 | -2.8194732E-16 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 |
| 17 | -6.237941E-18 | 5.5874907E-18 | 4.4827051E-20 |
| 18 | 4.783137E-17 | -7.2644707E-18 | 8.3868222E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.546 | mm | 0.0742 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.25 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.

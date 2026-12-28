# Camera lens, 7 elements, 6.84 mm, f/1.85

- lens: US9606338B2/example-3
- source: US9606338B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.84
- f_number: 1.85
- half_field_deg: 44.06
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 6.84 mm at f/1.85, with a half field of 44.06
degrees.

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
- Half field: 44.06 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.215 | 0.5 | 1.851348 / 40.1 | element 1, asphere |
| 2 | 8.3074 | 3.31 | air | asphere |
| 3 | 17.7379 | 2.2 | 1.945945 / 17.98 | element 2, asphere |
| 4 | 55.2264 | 18.12 | air | asphere |
| 5 | infinity | 1.1 | air | stop |
| 6 | 9.2517 | 3.4 | 1.743198 / 49.29 | element 3, asphere |
| 7 | 11768.2389 | 0.1 | air | asphere |
| 8 | 12.1703 | 2.41 | 1.592824 / 68.63 | element 4 |
| 9 | -31.6342 | 0.5 | 1.72825 / 28.46 | element 5 |
| 10 | 6.6588 | 1.4 | air |  |
| 11 | -1178.6884 | 1.75 | 1.496999 / 81.54 | element 6 |
| 12 | -17.335 | 5.87 | air |  |
| 13 | 42.3314 | 2.6 | 1.568672 / 58.5 | element 7, asphere |
| 14 | -22.7273 | 6.13 | air |  |
| 15 | infinity | 1.12 | 1.516798 / 64.2 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.899911 | 1.464328E-03 | -8.207413E-04 | 4.519368E-04 | -1.562506E-04 | 2.90851E-05 | -4.069968E-06 | 8.688854E-07 |
| 2 | -0.7495375 | 1.569318E-03 | -7.527244E-04 | 3.296059E-06 | 3.141758E-04 | -2.285775E-04 | 7.80593E-05 | -1.413101E-05 |
| 3 | -0.0002057 | -3.363413E-05 | -4.102973E-06 | -3.216976E-07 | 1.19826E-08 | 6.178454E-09 | 9.506904E-10 | 1.087023E-10 |
| 4 | -0.000055 | -3.846821E-05 | -5.169164E-06 | -1.767697E-07 | 1.406337E-09 | -5.136001E-10 | -1.64962E-10 | -1.913996E-11 |
| 6 | 0.202969 | -5.752476E-04 | 1.246007E-03 | -1.513062E-03 | 9.30746E-04 | -2.559142E-04 | -1.527347E-05 | 2.727388E-05 |
| 7 | 0.675441 | -5.456374E-04 | 1.061726E-03 | -7.804781E-04 | 3.4268E-04 | -2.850981E-05 | -3.65686E-05 | 1.379701E-05 |
| 13 | 0.413713 | -2.567629E-04 | -7.321594E-06 | -6.451056E-05 | 6.981431E-05 | -3.117657E-05 | 6.711133E-06 | -8.456921E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -1.383404E-07 | 7.624669E-09 | -6.167608E-10 | 1.899972E-10 | 6.414306E-12 | -5.304564E-12 | 3.969995E-13 |
| 2 | 1.158493E-06 | -5.019196E-08 | 3.576318E-08 | -9.505714E-09 | 4.225464E-10 | 6.202618E-11 | 1.843387E-11 |
| 3 | 1.081844E-11 | 1.000731E-12 | 9.551196E-14 | 9.64391E-15 | 1.191181E-15 | 1.860395E-16 | 3.139815E-17 |
| 4 | -9.498813E-13 | 1.027282E-13 | 3.552414E-14 | 6.335732E-15 | 8.971409E-16 | 1.25834E-16 | 1.93249E-17 |
| 6 | -4.45146E-06 | -6.790182E-07 | 1.949475E-07 | 2.206283E-08 | -6.759809E-09 | -7.614239E-10 | 2.095323E-10 |
| 7 | -4.383881E-07 | -7.147399E-07 | 1.512958E-07 | -1.746234E-09 | -5.085787E-09 | 1.328002E-09 | -1.579142E-10 |
| 13 | 1.153667E-07 | -1.322751E-08 | -3.259107E-09 | 1.851637E-09 | -3.318828E-10 | 3.406752E-12 | 6.640546E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | -3.172998E-14 | 8.157734E-15 | -8.244354E-16 | 2.656964E-17 |
| 2 | -5.99027E-12 | 4.419652E-13 | 2.573465E-15 | -9.81933E-16 |
| 3 | 4.916206E-18 | 6.765752E-19 | 7.340603E-20 | 7.300553E-21 |
| 4 | 3.580297E-18 | 7.413535E-19 | 1.623214E-19 | 3.340378E-20 |
| 6 | 2.583771E-11 | -9.982768E-12 | 9.47278E-13 | -3.05521E-14 |
| 7 | 1.090986E-11 | -2.546225E-12 | 4.990808E-13 | -3.043691E-14 |
| 13 | -4.05073E-13 | -1.020338E-13 | 1.410138E-14 | -4.876365E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.84 | mm | 0.0274 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

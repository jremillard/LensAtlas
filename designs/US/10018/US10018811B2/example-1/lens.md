# Camera lens, 13 elements, 16.48 mm, f/1.44

- lens: US10018811B2/example-1
- source: US10018811B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.48
- f_number: 1.44
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 16.48 mm at f/1.44, with a half field of
40.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.3268 | 2.2 | 1.84666 / 23.78 | element 1 |
| 2 | 18.2985 | 6.4628 | air |  |
| 3 | 101.4033 | 1.8 | 1.58313 / 59.37 | element 2, asphere |
| 4 | 24.8055 | 8.1652 | air | asphere |
| 5 | -54.0691 | 1.2 | 1.48749 / 70.24 | element 3 |
| 6 | 48.5554 | 0.7482 | air |  |
| 7 | 70.2046 | 5.44 | 2.001 / 29.13 | element 4 |
| 8 | -47.635 | 1.38 | 1.51742 / 52.43 | element 5 |
| 9 | 269.0688 | 0.1436 | air |  |
| 10 | 28.1259 | 5.35 | 1.883 / 40.76 | element 6 |
| 11 | 424.0469 | 5.5671 | air |  |
| 12 | 23.0504 | 3.32 | 1.816 / 46.62 | element 7 |
| 13 | 273.0245 | 0.13 | air |  |
| 14 | 49.5397 | 1 | 1.92286 / 18.9 | element 8 |
| 15 | 16.394 | 4.3829 | air |  |
| 16 | infinity | 3.8277 | air | stop |
| 17 | -11.7384 | 1.87 | 1.80348 / 40.45 | element 9, asphere |
| 18 | -13.2023 | 1.1383 | air | asphere |
| 19 | -29.6767 | 4.52 | 1.59282 / 68.62 | element 10 |
| 20 | -11.127 | 1.3 | 1.64769 / 33.79 | element 11 |
| 21 | -15.9271 | 0.13 | air |  |
| 22 | infinity | 6.01 | 1.497 / 81.61 | element 12 |
| 23 | -17.3654 | 1.0017 | air |  |
| 24 | 125.9601 | 2.8 | 1.94595 / 17.98 | element 13 |
| 25 | 52.8849 | 13.7445 | air |  |
| 26 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 27 | infinity | 2.1206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 2.0752596 | -2.6531748E-04 | 1.1298117E-04 | 4.1026774E-05 | -9.4555654E-06 | 6.1495285E-07 | -9.2607734E-10 | -3.2078817E-10 |
| 4 | -0.00423896 | -3.4957907E-04 | 1.1431746E-04 | 5.6230975E-05 | -1.3625626E-05 | 1.0481089E-06 | -1.4116031E-08 | -8.7386914E-10 |
| 17 | -0.51438177 | -1.3557524E-05 | 4.0045257E-06 | -2.7170685E-05 | 8.9246958E-06 | -4.6664264E-07 | -1.4315616E-07 | 9.7408852E-09 |
| 18 | -0.21846116 | 7.0877725E-05 | 4.3287259E-05 | 2.1066997E-05 | -5.3988528E-06 | 6.4638873E-07 | 1.3600375E-07 | -7.8107596E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.0029111E-10 | 1.0774764E-12 | 3.3183604E-13 | 1.9993012E-14 | -1.5700008E-15 | -8.1219883E-17 | 2.0351729E-18 |
| 4 | -1.1803106E-10 | 5.4917878E-12 | 4.566613E-13 | 1.2608406E-14 | -2.8484882E-15 | -7.2513713E-17 | 5.6553464E-18 |
| 17 | 7.5130458E-09 | -2.0995964E-10 | -3.4306612E-10 | 4.1858436E-11 | -7.3662898E-13 | 1.9227467E-13 | -3.9619707E-14 |
| 18 | -5.0942183E-09 | 6.9123977E-11 | 1.932942E-10 | -2.0721434E-11 | 1.3892855E-13 | -9.558983E-14 | 2.0599768E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 3.8188631E-19 | -1.1250958E-20 | -3.0246245E-22 | 1.0493545E-23 |
| 4 | 5.326996E-19 | -2.4152388E-20 | -4.4861106E-22 | 2.2384282E-23 |
| 17 | -1.69503E-15 | 6.0255568E-16 | -3.2537737E-17 | 4.4063532E-19 |
| 18 | 1.0951853E-15 | -3.1633447E-16 | 1.3778648E-17 | -4.4916662E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.48 | mm | 0.0659 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

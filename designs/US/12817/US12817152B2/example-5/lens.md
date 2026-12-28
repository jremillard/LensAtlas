# Camera lens, 8 elements, 48.849 mm, f/3.6

- lens: US12817152B2/example-5
- source: US12817152B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.849
- f_number: 3.6
- half_field_deg: 28.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 48.849 mm at f/3.6, with a half field of 28.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.7438 | 1.012 | 1.711 / 30.99 | element 1 |
| 2 | 9.30341 | 4.94 | 1.7646 / 51.54 | element 2 |
| 3 | 38.26664 | 4.235 | air |  |
| 4 | infinity | 4.502 | air | stop |
| 5 | -19.72145 | 4.093 | 1.67791 / 31.58 | element 3 |
| 6 | -9.09142 | 1.043 | 1.59223 / 40.72 | element 4 |
| 7 | -16.45048 | 1.072 | air |  |
| 8 | -10.95642 | 1 | 1.65926 / 32.91 | element 5, asphere |
| 9 | -16.5654 | 10.66 | air | asphere |
| 10 | -150.57143 | 3.476 | 1.74074 / 53.93 | element 6, asphere |
| 11 | -270.74197 | 2.131 | air | asphere |
| 12 | -33.34303 | 1.359 | 1.9 / 25.5 | element 7 |
| 13 | -59.28765 | 0.971 | air |  |
| 14 | -10920.50594 | 3.957 | 1.99999 / 28 | element 8 |
| 15 | -271.34175 | 5.851 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | -1.3994655E-04 | 4.6881691E-05 | -3.6797712E-06 | -1.1250181E-07 | 3.1726988E-08 | 2.80098E-09 | -5.5908626E-11 |
| 9 | 0 | -8.7563548E-05 | 3.6977747E-05 | -3.2943481E-06 | 8.8528401E-08 | 1.9983889E-08 | 4.6426156E-10 | -9.8033759E-11 |
| 10 | 0 | -6.8169094E-05 | -2.9550773E-07 | -2.6092955E-09 | 5.4827387E-09 | 1.1500686E-10 | 5.1440612E-12 | 1.8719917E-13 |
| 11 | 0 | -6.851444E-05 | -2.9438723E-07 | -1.233219E-08 | 3.0617007E-09 | 5.2436162E-11 | 4.6094937E-12 | -2.0952761E-13 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 8 | -2.1747294E-11 | -2.0857581E-12 | 1.5009761E-13 | 1.1282962E-14 | -3.2078743E-16 | -9.5036987E-17 | -1.2135664E-17 |
| 9 | -3.8580826E-12 | -3.8183926E-13 | 1.7632345E-15 | 4.2868939E-15 | 7.4343693E-16 | -1.6252247E-16 | -1.2066486E-18 |
| 10 | 4.4528106E-15 | 1.449921E-16 | 1.0210713E-18 | -2.5811816E-18 | -1.6970353E-19 | -7.3315059E-21 | -1.7122224E-22 |
| 11 | -1.7513253E-14 | -8.0898568E-16 | -1.9303835E-17 | 6.2221369E-19 | 1.2081208E-19 | 1.1399414E-20 | 2.943835E-22 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 8 | -1.3911605E-18 | -2.7079497E-19 | 5.9977169E-20 |
| 9 | 4.942566E-19 | 6.3557776E-20 | -2.9377627E-21 |
| 10 | 1.8846793E-23 | 2.2266919E-24 | -6.2620142E-26 |
| 11 | 9.7661309E-24 | -1.0627816E-24 | -5.2408732E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.849 | mm | 0.195 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.851 | mm | 0.0244 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

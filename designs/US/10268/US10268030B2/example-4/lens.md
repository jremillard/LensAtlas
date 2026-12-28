# Camera lens, 15 elements, 16.502 mm, f/4.1

- lens: US10268030B2/example-4
- source: US10268030B2
- example: Example 4, TABLE-US-00013 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.502
- f_number: 4.1
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 9 aspheric surfaces. The focal length is 16.502 mm at f/4.1, with a half field of 43.4
degrees.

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
- Half field: 43.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.65215 | 1.625 | 1.85896 / 22.73 | element 1 |
| 2 | 62.93823 | 8.727 | 1.72916 / 54.68 | element 2 |
| 3 | 663.41139 | 0.406 | air |  |
| 4 | 62.655 | 5.582 | 1.788 / 47.37 | element 3 |
| 5 | 177.43645 | 0.375 | air |  |
| 6 | 174.49703 | 0.88 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 12.2638 | 6.793 | air | asphere |
| 8 | -38.52917 | 0.78 | 1.883 / 40.76 | element 5 |
| 9 | 272.12189 | 0.271 | air |  |
| 10 | 30.32679 | 3.855 | 1.95906 / 17.47 | element 6 |
| 11 | -291.32578 | 9.972 | air |  |
| 12 | -73.19399 | 0.909 | 1.7433 / 49.33 | element 7, asphere |
| 13 | 41.42909 | 5.397 | air | asphere |
| 14 | 16.95382 | 5.891 | 1.62263 / 58.16 | element 8, asphere |
| 15 | -32.14735 | 0.997 | air | asphere |
| 16 | infinity | 2.8 | air | stop |
| 17 | 23.99578 | 5.284 | 1.59522 / 67.73 | element 9 |
| 18 | -15.88431 | 1.031 | 1.92286 / 18.9 | element 10 |
| 19 | -41.43676 | 2.061 | air |  |
| 20 | -270.82021 | 2.394 | 1.95906 / 17.47 | element 11 |
| 21 | -41.48242 | 0.76 | 1.762 / 40.1 | element 12 |
| 22 | 21.03523 | 1.998 | air |  |
| 23 | -420.06426 | 2.272 | 1.58313 / 59.46 | element 13, asphere |
| 24 | -24.36365 | 2.423 | air | asphere |
| 25 | -16.87761 | 0.75 | 1.6393 / 44.87 | element 14 |
| 26 | -45.50435 | 1.053 | air |  |
| 27 | -77.81568 | 3.656 | 1.85545 / 36.6 | element 15, asphere |
| 28 | -30.73888 | 10.74 | air |  |
| 29 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 30 | infinity | 1.31 | air |  |
| 31 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 32 | infinity | 1.137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | -5.9807145 | 7.6164035E-05 | -8.7721018E-06 | 2.0956878E-07 | 3.7781111E-09 | 1.0980496E-09 | -1.0511846E-10 | -9.5854967E-13 |
| 7 | -0.955709178 | 1.3286098E-04 | -3.7702682E-06 | -3.2625608E-07 | 1.1780675E-08 | 2.4647301E-08 | -3.5638524E-09 | 3.8965896E-11 |
| 12 | -5.4583013 | -4.1120863E-04 | 2.349018E-05 | 6.0250518E-06 | -2.6096197E-07 | -6.702287E-08 | 1.1956612E-09 | -1.1148198E-11 |
| 13 | 3.9201896 | -4.2672794E-04 | 2.3967381E-05 | 6.6018556E-06 | -3.9359259E-07 | -5.6549881E-08 | -1.3389103E-09 | 4.0512087E-10 |
| 14 | -1.66489308 | 9.3860044E-06 | 2.3606663E-06 | -7.1240465E-07 | 1.4564986E-07 | -2.4984537E-09 | -1.4385123E-09 | -3.9491818E-13 |
| 15 | -3.3646955 | 2.8525632E-05 | -3.1522393E-06 | 7.8925168E-07 | -7.1435556E-08 | -4.9129808E-09 | 1.7136681E-09 | -3.539929E-11 |
| 23 | 3.3050573 | -4.7103879E-05 | -6.2174344E-06 | -3.4667231E-07 | 1.398109E-07 | -8.7718593E-08 | 5.9432616E-09 | -3.6033632E-10 |
| 24 | -5.8340114 | -3.7106354E-05 | -7.8801678E-06 | 2.5052217E-06 | -5.3636374E-07 | -1.7367837E-08 | 1.115972E-08 | -6.2018411E-10 |
| 27 | -0.1101395 | 6.0288683E-07 | 0 | -9.2994823E-10 | 0 | -4.8402485E-12 | 0 | 1.3117909E-14 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 6 | 3.4663362E-13 | 7.8212317E-15 | -2.2507751E-15 | 7.6345452E-17 | 5.4615288E-19 | -1.5977448E-19 | 9.7239702E-21 |
| 7 | 4.2637223E-11 | -5.2891911E-12 | 2.3331205E-13 | -1.7915014E-15 | 3.1815047E-16 | -4.990338E-18 | 1.4364516E-17 |
| 12 | 4.5884904E-11 | -1.0410964E-12 | 8.1534329E-13 | 8.0577502E-14 | 5.6695794E-15 | -9.7788293E-15 | 6.0668482E-16 |
| 13 | 3.7458865E-11 | 5.649643E-12 | -2.4004981E-13 | -6.1787291E-14 | -1.4597836E-14 | 1.2097149E-15 | -1.6001319E-17 |
| 14 | 1.3327581E-11 | 6.2758723E-13 | -5.3038388E-14 | -2.5013432E-14 | 3.9212783E-15 | -2.0702163E-16 | 1.2430851E-17 |
| 15 | -1.9649072E-11 | 1.8239007E-12 | -8.1766216E-14 | -5.5017106E-15 | 4.8394793E-15 | -5.6612542E-16 | 9.6361364E-18 |
| 23 | 1.5055756E-10 | 1.2009641E-11 | -7.3480761E-12 | -2.0069955E-12 | 3.0628984E-13 | 2.248669E-14 | 2.3832367E-14 |
| 24 | -2.5276096E-10 | 5.6235357E-11 | -2.2970468E-12 | -4.3505019E-13 | -7.7951201E-14 | 1.9733451E-14 | -1.2274615E-15 |
| 27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 6 | -4.7713072E-22 | 5.966128E-23 | -2.5066115E-24 |
| 7 | -3.0340986E-18 | 1.4209151E-19 | 1.2214035E-22 |
| 12 | 3.9480484E-17 | 1.1673167E-18 | -3.7561139E-19 |
| 13 | 1.190458E-17 | 1.2466559E-19 | -8.9349546E-20 |
| 14 | -3.1605364E-18 | 2.4592521E-19 | -2.8220143E-21 |
| 15 | 3.2396177E-18 | -5.0273649E-19 | 2.7443141E-20 |
| 23 | -4.1363022E-15 | -4.9765125E-16 | 8.1731203E-17 |
| 24 | 6.8160896E-16 | -1.3535652E-16 | 7.0997217E-18 |
| 27 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.502 | mm | 0.066 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

# Camera lens, 17 elements, 16.492 mm, f/2.88

- lens: US9746649B2/example-2
- source: US9746649B2
- example: Example 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.492
- f_number: 2.88
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements and 6 aspheric surfaces. The focal length is 16.492 mm at f/2.88, with a half field of 43.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.44254 | 1.81 | 1.84661 / 23.88 | element 1 |
| 2 | 48.31867 | 6 | 1.618 / 63.33 | element 2 |
| 3 | 95.72888 | 0.1 | air |  |
| 4 | 49.20902 | 6.512 | 1.755 / 52.32 | element 3 |
| 5 | 154.36104 | 1 | air |  |
| 6 | 166.66082 | 2 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 12.87033 | 8.647 | air | asphere |
| 8 | -37.26424 | 1.01 | 1.6968 / 55.53 | element 5 |
| 9 | 16.63285 | 7.779 | 1.90366 / 31.31 | element 6 |
| 10 | -47.15324 | 1.412 | air |  |
| 11 | -23.28964 | 1 | 1.72916 / 54.68 | element 7 |
| 12 | -53.90192 | 19.982 | air |  |
| 13 | 32.79803 | 4 | 1.68893 / 31.16 | element 8, asphere |
| 14 | -435.72457 | 2 | air | asphere |
| 15 | infinity | 3.25 | air | stop |
| 16 | 25.23382 | 1.01 | 1.92286 / 18.9 | element 9 |
| 17 | 17.17597 | 6.399 | 1.497 / 81.54 | element 10 |
| 18 | -36.90322 | 0.5 | air |  |
| 19 | -105.78645 | 3.51 | 1.497 / 81.54 | element 11 |
| 20 | -20.26114 | 0.8 | 1.79952 / 42.22 | element 12 |
| 21 | 27.63093 | 1.254 | air |  |
| 22 | 18.78974 | 6.322 | 1.62087 / 63.88 | element 13, asphere |
| 23 | -21.61987 | 2 | air | asphere |
| 24 | 972.23964 | 0.8 | 1.618 / 63.33 | element 14 |
| 25 | 21.0878 | 1.955 | air |  |
| 26 | 192.68481 | 0.81 | 1.80518 / 25.42 | element 15 |
| 27 | 45.24288 | 2.2 | 1.497 / 81.54 | element 16 |
| 28 | -597.47357 | 2.77 | air |  |
| 29 | -167.22535 | 3 | 1.95906 / 17.47 | element 17 |
| 30 | -47.02002 | 19.692 | air |  |
| 31 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 32 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 33 | infinity | 0.508 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -2.079066E-05 | 5.0301042E-06 | -2.2580782E-07 | -2.114704E-08 | 1.8971048E-09 | 4.6926156E-11 | -8.0097565E-12 |
| 7 | -1.65707483 | 3.4578052E-05 | 1.7338444E-05 | -3.9506743E-06 | 6.3384844E-07 | -4.6708214E-08 | -1.6027268E-09 | 4.5667638E-10 |
| 13 | 0 | -1.2805886E-06 | -8.4541158E-06 | 1.5320931E-06 | -8.3453051E-08 | -6.8558113E-09 | 9.0350379E-10 | -9.6794672E-12 |
| 14 | 0 | 7.9960282E-07 | -6.4319161E-06 | 8.1815014E-07 | 1.8444749E-08 | -7.1598897E-09 | -2.1326637E-10 | 6.2609571E-11 |
| 22 | 0 | -6.9438028E-05 | 5.1694854E-06 | -5.3141923E-07 | -5.4939173E-08 | 1.3456267E-08 | 6.2400311E-10 | -2.3068662E-10 |
| 23 | 0 | 4.2172253E-07 | 2.4603725E-06 | 5.6813906E-07 | -2.5134824E-07 | 2.1034835E-08 | 2.2589783E-09 | -3.9432402E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 6 | -5.679711E-14 | 2.311429E-14 | 1.8100796E-17 | -4.5226749E-17 | 3.9766943E-19 | 2.3880803E-20 |
| 7 | -4.3832129E-12 | -2.2424127E-12 | 1.9261678E-14 | 5.7153805E-15 | 3.6051947E-16 | -2.8728456E-17 |
| 13 | -1.0444535E-12 | -1.2103292E-15 | 0 | 0 | 0 | 0 |
| 14 | 3.1119769E-13 | -1.6732195E-13 | 0 | 0 | 0 | 0 |
| 22 | -3.650248E-12 | 2.2954541E-12 | 2.7633652E-14 | -1.4614387E-14 | -1.232649E-16 | 4.5852693E-17 |
| 23 | -5.8112435E-12 | 2.9647347E-12 | 9.7998563E-15 | -1.1245406E-14 | -6.0807879E-16 | 6.4589171E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.492 | mm | 0.066 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, aspheric
  terms.
- A13-A16 are printed with only two values per block of three surfaces; they are assigned to
  surfaces 6, 7 and 22, 23, which a ray trace confirms.

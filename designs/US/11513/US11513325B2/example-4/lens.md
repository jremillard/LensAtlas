# Wide-angle lens, 22 elements, -9.002 mm, f/2.49

- lens: US11513325B2/example-4
- source: US11513325B2
- example: Numerical Example 4, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -9.002
- f_number: 2.49
- half_field_deg: 91.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent
"Projection lens system and image projection device". It has 22 elements with spherical surfaces
only. The focal length is -9.002 mm at f/2.49, with a half field of 91.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4200 from surface 1.
- Stop: surface 33.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 91.6 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.2907 | 3.5 | 1.90366 / 31.3 | element 1 |
| 2 | 30.4627 | 9.8736 | air |  |
| 3 | 74.2312 | 2.5 | 1.8042 / 46.5 | element 2 |
| 4 | 20.1829 | 4.0213 | air |  |
| 5 | 27.5357 | 2 | 1.59349 / 67 | element 3 |
| 6 | 16.5929 | 33.0314 | air |  |
| 7 | 1306.6561 | 2.5 | 1.497 / 81.6 | element 4 |
| 8 | -33.583 | 5.2158 | air |  |
| 9 | 163.2033 | 5 | 1.497 / 81.6 | element 5 |
| 10 | -24.4991 | 0.8772 | air |  |
| 11 | -25.3778 | 2 | 1.5927 / 35.4 | element 6 |
| 12 | 58.3979 | 3.3992 | air |  |
| 13 | 283.0726 | 6.691 | 1.497 / 81.6 | element 7 |
| 14 | -29.8565 | 24.4941 | air |  |
| 15 | 60.1153 | 13.6155 | 1.497 / 81.6 | element 8 |
| 16 | -60.1153 | 0.3656 | air |  |
| 17 | -72.4751 | 2.5 | 1.64769 / 33.8 | element 9 |
| 18 | 53.4388 | 7.9745 | air |  |
| 19 | 251.5142 | 9.5611 | 1.80809 / 22.8 | element 10 |
| 20 | -67.4823 | 2.1032 | air |  |
| 21 | 54.3681 | 10 | 1.80809 / 22.8 | element 11 |
| 22 | 456.193 | 25.1331 | air |  |
| 23 | -95.9665 | 5 | 1.48749 / 70.4 | element 12 |
| 24 | -40.635 | 0.2954 | air |  |
| 25 | -47.8971 | 2 | 1.72825 / 28.3 | element 13 |
| 26 | 47.8971 | 64.2537 | air |  |
| 27 | -1901.1433 | 11 | 1.673 / 38.3 | element 14 |
| 28 | -70.9752 | 87.2549 | air |  |
| 29 | 129.521 | 2.2 | 1.48749 / 70.4 | element 15 |
| 30 | 69.3516 | 6.4706 | air |  |
| 31 | 106.6822 | 6 | 1.5927 / 35.4 | element 16 |
| 32 | -404.6206 | 59.1487 | air |  |
| 33 | infinity | 62.6265 | air | stop in the patent, stop |
| 34 | 137.5982 | 2.2 | 1.738 / 32.3 | element 17 |
| 35 | 67.9486 | 3.5029 | air |  |
| 36 | 107.8962 | 9.2612 | 1.4586 / 90.2 | element 18 |
| 37 | -53.8145 | 0.2 | air |  |
| 38 | -80.6117 | 2.2 | 1.738 / 32.3 | element 19 |
| 39 | 80.6117 | 0.4 | air |  |
| 40 | 90.3815 | 11.2669 | 1.4586 / 90.2 | element 20 |
| 41 | -47.7429 | 2.5096 | air |  |
| 42 | -44.2595 | 2.2 | 1.738 / 32.3 | element 21 |
| 43 | -67.2888 | 0.2 | air |  |
| 44 | 73.0875 | 8 | 1.8042 / 46.5 | element 22 |
| 45 | -1277.586 | 16.3807 | air |  |
| 46 | infinity | 91 | 1.5168 / 64.2 |  |
| 47 | infinity | 1 | air |  |
| 48 | infinity | 1 | 1.47401 / 65.4 |  |
| 49 | infinity | 1 | air |  |
| 50 | infinity | 3 | 1.50847 / 61.2 |  |
| 51 | infinity | 1.008164 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -9.0016 | mm | 0.036 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.01074 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Image height 14.4018 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, back
  focus, distance to the image, object distance.
- **Doubtful value** `bf` (calculated 0.988977): value is the effective diameter column of the BF
  row; printed BF is 1.01074.

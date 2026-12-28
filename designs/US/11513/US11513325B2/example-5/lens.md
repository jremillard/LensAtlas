# Wide-angle lens, 22 elements, -9.702 mm, f/2.49

- lens: US11513325B2/example-5
- source: US11513325B2
- example: Numerical Example 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -9.702
- f_number: 2.49
- half_field_deg: 90.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent
"Projection lens system and image projection device". It has 22 elements with spherical surfaces
only. The focal length is -9.702 mm at f/2.49, with a half field of 90.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4050 from surface 1.
- Stop: surface 33.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.1 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.5419 | 4 | 1.90366 / 31.3 | element 1 |
| 2 | 43.403 | 0.2 | air |  |
| 3 | 43.4247 | 3 | 1.92286 / 20.9 | element 2 |
| 4 | 28.6077 | 13.4475 | air |  |
| 5 | 142.0402 | 2.5 | 1.59349 / 67 | element 3 |
| 6 | 16.6602 | 40.1971 | air |  |
| 7 | -190.8763 | 5 | 1.497 / 81.6 | element 4 |
| 8 | -29.8776 | 0.2 | air |  |
| 9 | 119.7205 | 9.4883 | 1.497 / 81.6 | element 5 |
| 10 | -36.9004 | 0.3864 | air |  |
| 11 | -42.0613 | 2 | 1.5927 / 35.4 | element 6 |
| 12 | 55.7856 | 4.0703 | air |  |
| 13 | 113.8007 | 9.7742 | 1.497 / 81.6 | element 7 |
| 14 | -43.5237 | 19.4083 | air |  |
| 15 | 64.1031 | 16.1471 | 1.497 / 81.6 | element 8 |
| 16 | -64.1031 | 0.2 | air |  |
| 17 | -74.1266 | 2.5 | 1.64769 / 33.8 | element 9 |
| 18 | 59.0095 | 14.508 | air |  |
| 19 | 162.7346 | 11.0922 | 1.80809 / 22.8 | element 10 |
| 20 | -96.5592 | 0.2 | air |  |
| 21 | 51.0562 | 10.2463 | 1.80809 / 22.8 | element 11 |
| 22 | 190.7509 | 24.4907 | air |  |
| 23 | -71.7737 | 5 | 1.48749 / 70.4 | element 12 |
| 24 | -46.9837 | 0.2693 | air |  |
| 25 | -54.8248 | 2 | 1.72825 / 28.3 | element 13 |
| 26 | 54.8248 | 78.9827 | air |  |
| 27 | 5260.5406 | 11 | 1.673 / 38.3 | element 14 |
| 28 | -82.9715 | 60.1473 | air |  |
| 29 | 129.0874 | 2.2 | 1.48749 / 70.4 | element 15 |
| 30 | 64.3392 | 10 | air |  |
| 31 | 96.6177 | 7 | 1.5927 / 35.4 | element 16 |
| 32 | -747.9579 | 55 | air |  |
| 33 | infinity | 56.8849 | air | stop in the patent, stop |
| 34 | 131.5079 | 2.2 | 1.738 / 32.3 | element 17 |
| 35 | 65.307 | 3.7153 | air |  |
| 36 | 100.5243 | 10.6122 | 1.4586 / 90.2 | element 18 |
| 37 | -53.3112 | 0.2 | air |  |
| 38 | -78.1518 | 2.2 | 1.738 / 32.3 | element 19 |
| 39 | 78.1518 | 1.012 | air |  |
| 40 | 90.6328 | 13.059 | 1.4586 / 90.2 | element 20 |
| 41 | -47.2382 | 0.8609 | air |  |
| 42 | -45.4618 | 2.2 | 1.738 / 32.3 | element 21 |
| 43 | -68.2875 | 0.2 | air |  |
| 44 | 74.3069 | 8 | 1.8042 / 46.5 | element 22 |
| 45 | -1234.88 | 16.2 | air |  |
| 46 | infinity | 91 | 1.5168 / 64.2 |  |
| 47 | infinity | 1 | air |  |
| 48 | infinity | 1 | 1.47401 / 65.4 |  |
| 49 | infinity | 1 | air |  |
| 50 | infinity | 3 | 1.50847 / 61.2 |  |
| 51 | infinity | 1.013714 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -9.702 | mm | 0.0388 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.01555 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Image height 15.2985 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, back
  focus, distance to the image, object distance.
- **Doubtful value** `bf` (calculated 0.990625): value is the effective diameter column of the BF
  row; printed BF is 1.01555.

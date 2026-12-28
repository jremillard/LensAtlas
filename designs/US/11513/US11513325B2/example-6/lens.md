# Wide-angle lens, 22 elements, -8.652 mm, f/2.49

- lens: US11513325B2/example-6
- source: US11513325B2
- example: Numerical Example 6, TABLE-US-00022 in text.md
- type: wide-angle lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -8.652
- f_number: 2.49
- half_field_deg: 102
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent
"Projection lens system and image projection device". It has 22 elements with spherical surfaces
only. The focal length is -8.652 mm at f/2.49, with a half field of 102 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 5200 from surface 1.
- Stop: surface 33.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 102.0 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.4679 | 4 | 1.90366 / 31.3 | element 1 |
| 2 | 35.5031 | 9.9999 | air |  |
| 3 | 65.2926 | 2.5 | 1.72916 / 54.7 | element 2 |
| 4 | 21.1142 | 4.5807 | air |  |
| 5 | 29.1132 | 2 | 1.62041 / 60.3 | element 3 |
| 6 | 13.4168 | 19.5594 | air |  |
| 7 | 197.6848 | 15 | 1.497 / 81.6 | element 4 |
| 8 | -26.2895 | 0.2 | air |  |
| 9 | -2228.7527 | 5.5731 | 1.497 / 81.6 | element 5 |
| 10 | -20.0252 | 0.8684 | air |  |
| 11 | -20.5681 | 2 | 1.5927 / 35.4 | element 6 |
| 12 | 57.1925 | 3.9803 | air |  |
| 13 | 433.885 | 8.4084 | 1.497 / 81.6 | element 7 |
| 14 | -27.3679 | 19.5156 | air |  |
| 15 | 65.8008 | 15.5212 | 1.497 / 81.6 | element 8 |
| 16 | -65.8008 | 0.2 | air |  |
| 17 | -94.6531 | 2.5 | 1.64769 / 33.8 | element 9 |
| 18 | 55.5801 | 7.9665 | air |  |
| 19 | 276.6258 | 10.5127 | 1.80809 / 22.8 | element 10 |
| 20 | -69.4539 | 0.2 | air |  |
| 21 | 56.4044 | 11 | 1.80809 / 22.8 | element 11 |
| 22 | 520.6543 | 28.515 | air |  |
| 23 | -94.1475 | 5 | 1.48749 / 70.4 | element 12 |
| 24 | -41.6899 | 0.2 | air |  |
| 25 | -50.8193 | 2 | 1.72825 / 28.3 | element 13 |
| 26 | 50.8193 | 72.0357 | air |  |
| 27 | -26168.8248 | 10.7921 | 1.673 / 38.3 | element 14 |
| 28 | -78.2008 | 81.4968 | air |  |
| 29 | 123.4489 | 2.2 | 1.48749 / 70.2 | element 15 |
| 30 | 67.1752 | 10 | air |  |
| 31 | 106.4133 | 6 | 1.5927 / 35.4 | element 16 |
| 32 | -496.6774 | 60 | air |  |
| 33 | infinity | 57.7349 | air | stop in the patent, stop |
| 34 | 143.6854 | 2.2 | 1.738 / 32.3 | element 17 |
| 35 | 65.8763 | 3.6833 | air |  |
| 36 | 103.1514 | 10.2904 | 1.4586 / 90.2 | element 18 |
| 37 | -52.6152 | 0.2 | air |  |
| 38 | -78.6375 | 2.2 | 1.738 / 32.3 | element 19 |
| 39 | 78.6375 | 1.0772 | air |  |
| 40 | 93.5262 | 12.6812 | 1.4586 / 90.2 | element 20 |
| 41 | -46.5051 | 1.0073 | air |  |
| 42 | -44.0359 | 2.2 | 1.738 / 32.3 | element 21 |
| 43 | -68.5795 | 0.2 | air |  |
| 44 | 79.772 | 8 | 1.8042 / 46.5 | element 22 |
| 45 | -376.983 | 16.2 | air |  |
| 46 | infinity | 91 | 1.5168 / 64.2 |  |
| 47 | infinity | 1 | air |  |
| 48 | infinity | 1 | 1.47401 / 65.4 |  |
| 49 | infinity | 1 | air |  |
| 50 | infinity | 3 | 1.50847 / 61.2 |  |
| 51 | infinity | 1.011304 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -8.6519 | mm | 0.0346 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.01709 | mm | 0.006 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Image height 15.2911 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, back
  focus, distance to the image, object distance.
- **Doubtful value** `bf` (calculated 0.996976): value is the effective diameter column of the BF
  row; printed BF is 1.01709.

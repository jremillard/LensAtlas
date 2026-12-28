# Zoom lens, 9 elements, 2.344 to 2.509 mm, f/5.61

- lens: US10967794B2/example-6
- source: US10967794B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.344 to 2.509
- f_number: 5.61
- half_field_deg: 60 to 40
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, imaging device having zoom lens system, and vehicle having imaging device". It has 9
elements and 6 aspheric surfaces. The focal length is 2.344 to 2.509 mm at f/5.61, with a half field
of 60 to 40 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 |
|---|---|---|---|---|
| 1 | 2.3438 | 5.60771 | 60 | 1.8601 |
| 2 | 2.5094 | 5.60501 | 40 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 0.7 | 1.8042 / 46.5 | element 1 |
| 2 | 8.7757 | 0.1 | air |  |
| 3 | 7.7679 | 1 | 1.80998 / 40.9 | element 2, asphere |
| 4 | 4.6071 | 0.7537 | air | asphere |
| 5 | 2.8803 | 1.07 | 2.1042 / 17 | element 3 |
| 6 | 2.9651 | d6 | air |  |
| 7 | -3.3558 | 1.0252 | 1.92286 / 20.9 | element 4 |
| 8 | -2.8415 | 0.1407 | air |  |
| 9 | infinity | 0.3669 | air | stop |
| 10 | 1.9068 | 0.8569 | 1.68893 / 31.1 | element 5 |
| 11 | -1.2844 | 0.005 | 1.56732 / 42.8 | element 6 |
| 12 | -1.2844 | 0.3443 | 2.00272 / 19.3 | element 7 |
| 13 | 3.3715 | 0.5317 | air |  |
| 14 | 14.3846 | 1.8022 | 2.001 / 29.1 | element 8, asphere |
| 15 | -2.3995 | 0.1005 | air | asphere |
| 16 | 21.9263 | 0.7 | 2.00272 / 19.3 | element 9, asphere |
| 17 | 624.2774 | 0.9161 | air | asphere |
| 18 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 6.76079E-03 | -3.73238E-04 | -1.61278E-05 | -3.86062E-06 | 2.95204E-07 | 0 |
| 4 | 1.25412 | 9.14039E-03 | 3.64079E-04 | -3.39362E-04 | -2.13213E-07 | 2.02615E-06 | 0 |
| 14 | -12.7119 | 1.15476E-04 | -1.03669E-03 | -2.21666E-04 | 1.95387E-05 | 1.12181E-05 | -3.21579E-06 |
| 15 | -0.121834 | 3.37989E-03 | 8.11476E-04 | 7.24892E-05 | 3.92881E-06 | 1.17555E-07 | -8.13431E-07 |
| 16 | -46.1155 | 7.25744E-03 | -1.39294E-03 | 4.99065E-04 | -4.53181E-05 | 0 | 0 |
| 17 | 24835.4 | 2.99111E-02 | -2.6672E-03 | 1.27313E-03 | -1.41195E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.3438 | mm | 0.00938 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 60.0 deg, position 1 | 2.4002 | mm | 0.048 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 2.5094 | mm | 0.01 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 40.0 deg, position 2 | 2.4001 | mm | 0.048 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

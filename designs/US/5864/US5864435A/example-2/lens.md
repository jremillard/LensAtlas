# Zoom lens, 7 elements, 29.02 to 53.91 mm, f/4.63 to 7.78

- lens: US5864435A/example-2
- source: US5864435A
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.02 to 53.91
- f_number: 4.63 to 7.78
- half_field_deg: 36.4 to 22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co. Ltd. from the patent "Compact wide-angle zoom lens". It has 7
elements and 4 aspheric surfaces. The focal length is 29.02 to 53.91 mm at f/4.63 to 7.78, with a
half field of 36.4 to 22 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 29.02 | 4.63 | 36.4 | 7.15 | 10.031655 |
| 2 | 53.91 | 7.78 | 22 | 2.79 | 32.826983 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.239 | 1.42 | 1.76618 / 37.19 | element 1, asphere |
| 2 | 198.271 | 1.45 | air | asphere |
| 3 | 51.503 | 1.36 | 1.78988 / 39.34 | element 2 |
| 4 | 25.752 | 2.47 | 1.485 / 65.44 | element 3 |
| 5 | -25.754 | 0.15 | air |  |
| 6 | 50 | 3.03 | 1.48749 / 70.4 | element 4 |
| 7 | -9.551 | 0.8 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -60.253 | 1.8 | 1.4902 / 57.49 | element 5, asphere |
| 10 | -1978.114 | 0.4 | air | asphere |
| 11 | -5753.475 | 1.85 | 1.67652 / 31.68 | element 6 |
| 12 | -38.349 | 3.3 | air |  |
| 13 | -7.528 | 1.15 | 1.80035 / 46.41 | element 7 |
| 14 | -26.038 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.35232839 | 5.1717118E-05 | 2.2918629E-06 | -5.346511E-08 | -6.035396E-10 |
| 2 | 0.0007774 | 3.590477E-04 | 4.9073562E-06 | 6.2935548E-08 | -1.1480423E-09 |
| 9 | -0.10687788 | 1.8966194E-04 | 2.4385422E-06 | -1.8532359E-08 | 1.0384508E-09 |
| 10 | -0.00314293 | 1.8368083E-05 | 6.6685513E-07 | -2.2503411E-08 | 6.5933904E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.02 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 53.91 | mm | 0.216 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the angles the other way round, the smaller one for the short focal
  length. That is a misprint, and they are exchanged here.

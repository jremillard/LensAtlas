# Zoom lens, 10 elements, 2.3706 to 22.4075 mm, f/1.7 to 2.37

- lens: US6342973B1/example-8
- source: US6342973B1
- example: Numerical example 8, tables 24 to 26, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.3706 to 22.4075
- f_number: 1.7 to 2.37
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 2.3706 to 22.4075 mm at f/1.7 to 2.37. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 2.3706 | 1.7 | 0.725 | 8.9435 | 3.9868 | 4.5312 | 1.188931 |
| 2 | 15.138 | 2.15 | 7.7405 | 1.928 | 1.1666 | 7.3514 | 1.193702 |
| 3 | 22.4075 | 2.37 | 8.7685 | 0.9 | 1.7846 | 6.7334 | 1.178348 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 0.85 | 1.84666 / 23.8 | element 1 |
| 2 | 20.9681 | 2.409 | 1.58913 / 61.3 | element 2 |
| 3 | -24.9611 | 0.2 | air |  |
| 4 | 9.6082 | 1.7884 | 1.6935 / 53.3 | element 3, asphere |
| 5 | 27.5686 | d5 | air |  |
| 6 | 14.8688 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 3.609 | 1.5608 | air |  |
| 8 | -3.9025 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 4.2076 | 1.23 | 1.84666 / 23.8 | element 6 |
| 10 | -63.6815 | d10 | air |  |
| 11 | 10.3199 | 1.1243 | 1.58313 / 59.5 | element 7, asphere |
| 12 | -23.9622 | 2.2 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 8.09 | 1.0337 | 1.58313 / 59.5 | element 8, asphere |
| 15 | infinity | 0.6 | 1.84666 / 23.8 | element 9 |
| 16 | 6.6961 | 1.837 | 1.6968 / 55.5 | element 10 |
| 17 | -8.5986 | d17 | air |  |
| 18 | infinity | 1.2 | 1.5168 / 64.2 | filter and cover as one block |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.8548E-05 | -1.965E-07 | -1.2307E-08 | 2.6566E-10 |
| 11 | 0 | -3.1362E-04 | 2.2597E-06 | -5.3882E-06 | 4.3755E-07 |
| 14 | 0 | -1.2259E-03 | 2.8396E-05 | -2.7403E-06 | 8.2012E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.3706 | mm | 0.00948 | printed | Numerical example 8, tables 24 to 26, in text.md |
| f_2 | focal length | position 2 | 15.138 | mm | 0.0606 | printed | Numerical example 8, tables 24 to 26, in text.md |
| f_3 | focal length | position 3 | 22.4075 | mm | 0.0896 | printed | Numerical example 8, tables 24 to 26, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** the term A4 of surface 14 is printed as 4.2259E-03. With -1.2259E-03 the
  axis rays meet within 0.014 mm at all three positions, as printed they miss each other by up to
  4.8 mm. Example 9 has the same fault.
- The table was read by an AI from the text of the patent and traced before it was taken.

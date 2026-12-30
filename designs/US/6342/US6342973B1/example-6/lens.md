# Zoom lens, 10 elements, 1 to 24.84 mm, f/1.65 to 2.97

- lens: US6342973B1/example-6
- source: US6342973B1
- example: Numerical example 6, tables 17 to 19, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 24.84
- f_number: 1.65 to 2.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 24.84 mm at f/1.65 to 2.97. The table gives 3 positions.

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
| 1 | 1 | 1.65 | 0.3137 | 9.9396 | 2.7096 | 2.2523 | 0.2999331 |
| 2 | 12.45 | 2.26 | 8.7019 | 1.5513 | 1.3949 | 3.567 | 0.3000445 |
| 3 | 24.84 | 2.97 | 9.7988 | 0.4544 | 3.0259 | 1.9487 | 0.2999543 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.5891 | 0.4131 | 1.84666 / 23.8 | element 1 |
| 2 | 10.2009 | 1.8002 | 1.48749 / 70.4 | element 2 |
| 3 | -45.1884 | 0.0826 | air |  |
| 4 | 8.917 | 1.0794 | 1.7725 / 49.6 | element 3 |
| 5 | 25.1976 | d5 | air |  |
| 6 | 20.4571 | 0.2479 | 1.834 / 37.3 | element 4 |
| 7 | 1.862 | 1.0558 | air |  |
| 8 | -4.5386 | 0.3841 | 1.5168 / 64.2 | element 5 |
| 9 | 2.5039 | 0.7313 | 1.84666 / 23.8 | element 6 |
| 10 | 11.4055 | d10 | air |  |
| 11 | 5.7775 | 0.6146 | 1.58313 / 59.5 | element 7 |
| 12 | -33.051 | 0.7023 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 4.1314 | 0.6826 | 1.6935 / 53.3 | element 8, asphere |
| 15 | -11.9694 | 0.3871 | 1.84666 / 23.8 | element 9 |
| 16 | 2.6654 | 0.943 | 1.62004 / 36.4 | element 10 |
| 17 | -4.5191 | d17 | air |  |
| 18 | infinity | 0.9672 | 1.5168 / 64.2 | filter and cover as one block |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 1.1657E-03 | 2.0356E-04 | -4.4165E-05 | 0 |
| 14 | 0 | -4.1693E-03 | 4.2124E-04 | -2.9889E-04 | 5.704E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical example 6, tables 17 to 19, in text.md |
| f_2 | focal length | position 2 | 12.45 | mm | 0.0498 | printed | Numerical example 6, tables 17 to 19, in text.md |
| f_3 | focal length | position 3 | 24.84 | mm | 0.0994 | printed | Numerical example 6, tables 17 to 19, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.

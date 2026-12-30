# Zoom lens, 7 elements, 5.4 to 10.5 mm, f/2.75 to 3.6

- lens: US6229655B1/example-8
- source: US6229655B1
- example: Example 8, table 8 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.4 to 10.5
- f_number: 2.75 to 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 5.4 to 10.5 mm at f/2.75 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d13 | d17 |
|---|---|---|---|---|---|
| 1 | 5.4 | 2.75 | 10.224 | 1 | 2.015861 |
| 2 | 7.5 | 3.1 | 5.176 | 3.307 | 2.029939 |
| 3 | 10.5 | 3.6 | 1.5 | 6.708 | 1.983848 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.652 | 1.2 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 8.289 | 1.623 | air |  |
| 3 | 26.068 | 0.9 | 1.79271 / 45.9 | element 2 |
| 4 | 5.496 | 1.179 | air |  |
| 5 | 7.356 | 1.921 | 1.84666 / 23.82 | element 3 |
| 6 | 15.373 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 7.124 | 3.411 | 1.85 / 40.04 | element 4 |
| 9 | -11.538 | 0.154 | air |  |
| 10 | -8.339 | 1.713 | 1.72418 / 25.37 | element 5 |
| 11 | 5.686 | 0.401 | air |  |
| 12 | 10.731 | 2.078 | 1.7545 / 51.57 | element 6 |
| 13 | -18.326 | d13 | air |  |
| 14 | 8.148 | 3.002 | 1.5251 / 56.38 | element 7, asphere |
| 15 | 16.995 | 0.795 | air |  |
| 16 | infinity | 3.4 | 1.54426 / 69.6 | plane plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.5951E-04 | 1.4779E-07 | 5.6026E-08 |
| 14 | 0 | -2.7776E-04 | 2.3365E-06 | 1.9731E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.4 | mm | 0.0216 | printed | Example 8, table 8 in text.md |
| f_2 | focal length | position 2 | 7.5 | mm | 0.03 | printed | Example 8, table 8 in text.md |
| f_3 | focal length | position 3 | 10.5 | mm | 0.042 | printed | Example 8, table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0011 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.

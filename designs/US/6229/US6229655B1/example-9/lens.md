# Zoom lens, 6 elements, 5.4 to 10.5 mm, f/2.73 to 3.6

- lens: US6229655B1/example-9
- source: US6229655B1
- example: Example 9, table 9 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.4 to 10.5
- f_number: 2.73 to 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 5.4 to 10.5 mm at f/2.73 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d11 | d15 |
|---|---|---|---|---|---|
| 1 | 5.4 | 2.73 | 14.827 | 1 | 2.037785 |
| 2 | 7.5 | 3.1 | 7.138 | 2.921 | 2.01504 |
| 3 | 10.5 | 3.6 | 1.5 | 5.663 | 1.974123 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.355 | 1.1 | 1.72677 / 52.55 | element 1 |
| 2 | 6.927 | 3.324 | air |  |
| 3 | 23.902 | 1.94 | 1.5834 / 30.23 | element 2, asphere |
| 4 | -100.448 | d4 | air |  |
| 5 | infinity | 1.5 | air | stop |
| 6 | 5.036 | 3.339 | 1.77742 / 47.95 | element 3 |
| 7 | -12.586 | 0.234 | air |  |
| 8 | -10.396 | 0.8 | 1.7985 / 22.6 | element 4 |
| 9 | 16.524 | 0.74 | air |  |
| 10 | -7.142 | 1.2 | 1.5834 / 30.23 | element 5 |
| 11 | -26.834 | d11 | air | asphere |
| 12 | 15.086 | 2.096 | 1.48749 / 70.44 | element 6 |
| 13 | -14.941 | 0.5 | air |  |
| 14 | infinity | 3.4 | 1.54426 / 69.6 | plane plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.4908E-04 | -6.2198E-08 | 1.0295E-07 |
| 11 | 0 | 3.9625E-03 | 1.6585E-04 | 1.3563E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.4 | mm | 0.0216 | printed | Example 9, table 9 in text.md |
| f_2 | focal length | position 2 | 7.5 | mm | 0.03 | printed | Example 9, table 9 in text.md |
| f_3 | focal length | position 3 | 10.5 | mm | 0.042 | printed | Example 9, table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0028 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.

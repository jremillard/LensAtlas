# Zoom lens, 10 elements, 4.5 to 12.9 mm, f/2 to 3.45

- lens: US6728482B2/example-5
- source: US6728482B2
- example: Example 5 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 12.9
- f_number: 2 to 3.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging device and digital camera using the
imaging device". It has 10 elements and 5 aspheric surfaces. The focal length is 4.5 to 12.9 mm at
f/2 to 3.45. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 2 | 1.5 | 12.201 | 0.9 | 2.658 | 0.7505915 |
| 2 | 7.9 | 2.69 | 4.764 | 3.853 | 1.2 | 7.442 | 0.7516373 |
| 3 | 12.9 | 3.45 | 1.5 | 1.149 | 1.501 | 13.108 | 0.7537651 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.225 | 0.8 | 1.58913 / 61.11 | element 1 |
| 2 | 9.824 | 2.288 | air |  |
| 3 | infinity | 8 | 1.84666 / 23.82 | element 2 |
| 4 | infinity | d4 | air |  |
| 5 | 37.705 | 0.8 | 1.48749 / 70.44 | element 3 |
| 6 | 4.423 | 0.5 | air | asphere |
| 7 | 5.513 | 2 | 1.85 / 40.04 | element 4 |
| 8 | 8.515 | d8 | air | asphere |
| 9 | infinity | 0.65 | air | stop |
| 10 | 6.604 | 4.885 | 1.7545 / 51.57 | element 5 |
| 11 | -7.48 | 0.01 | 1.514 / 42.83 | element 6 |
| 12 | -7.48 | 0.8 | 1.7985 / 22.6 | element 7 |
| 13 | -19.278 | d13 | air |  |
| 14 | -7.554 | 0.8 | 1.5834 / 30.23 | element 8 |
| 15 | 153.332 | d15 | air | asphere |
| 16 | 7.127 | 4.046 | 1.5251 / 56.38 | element 9, asphere |
| 17 | -66.811 | 1 | air | asphere |
| 18 | infinity | 1.5 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.3188674E-04 | -1.1077449E-04 | 3.6905376E-06 | -2.9138999E-07 |
| 8 | 0 | -7.2069648E-05 | 4.5751204E-05 | 7.2652405E-07 | 0 |
| 15 | 0 | 1.5958174E-03 | -1.1349576E-05 | 1.9068718E-05 | -9.4307372E-07 |
| 16 | 0 | -2.0231807E-04 | 9.2943008E-05 | -3.9179305E-06 | 1.5776897E-07 |
| 17 | 0 | 1.1215385E-03 | 2.9269875E-05 | 1.2347517E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 7.9 | mm | 0.0316 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 12.9 | mm | 0.0516 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the radius of surface 11 as 7.480. It is the other side of the thin cement layer
  at surface 12 (-7.480), so the sign is lost.
- The table was read by an AI from the text of the patent and traced before it was taken.

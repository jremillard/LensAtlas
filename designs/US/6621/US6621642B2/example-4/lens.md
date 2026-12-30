# Zoom lens, 4 elements, 2.6 to 7.6 mm, f/2.11 to 4.1

- lens: US6621642B2/example-4
- source: US6621642B2
- example: Example 4 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.6 to 7.6
- f_number: 2.11 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 4 elements and 6
aspheric surfaces. The focal length is 2.6 to 7.6 mm at f/2.11 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 2.6 | 2.11 | 7.362 | 0.8 | 0.3642791 |
| 2 | 5.3 | 3.16 | 2.1 | 2.701 | 0.3790568 |
| 3 | 7.6 | 4.1 | 0.5 | 4.446 | 0.3275602 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2882.841 | 0.9 | 1.522 / 52.2 | element 1, asphere |
| 2 | 3.64 | d2 | air | asphere |
| 3 | infinity | 0.2 | air | stop |
| 4 | 3.011 | 4.82 | 1.6283 / 57.19 | element 2, asphere |
| 5 | -17.224 | d5 | air | asphere |
| 6 | 5.25 | 0.9 | 1.522 / 52.2 | element 3, asphere |
| 7 | 7.217 | 0.153 | air | asphere |
| 8 | infinity | 2 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.2542E-03 | -3.0297E-04 | 5.3519E-06 | 3.333E-09 |
| 2 | 0 | 3.6481E-03 | 6.3853E-04 | -1.3617E-04 | 4.1867E-06 |
| 4 | 0 | -2.7822E-03 | -1.8371E-04 | 1.56E-05 | -9.7961E-06 |
| 5 | 0 | 1.2239E-02 | -4.164E-02 | 7.4534E-02 | -4.6732E-02 |
| 6 | 0 | -2.5633E-02 | 5.6552E-03 | -3.3719E-03 | 6.1951E-04 |
| 7 | 0 | -1.8834E-02 | -1.0378E-03 | -6.3473E-04 | 2.0297E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.6 | mm | 0.051 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 5.3 | mm | 0.051 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.051 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal lengths with one decimal only.
- The last two surfaces are a plane-parallel plate in front of the image sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.

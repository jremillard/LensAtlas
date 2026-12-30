# Zoom lens, 10 elements, 39 to 150.3 mm, f/4.64 to 13.36

- lens: US6327100B1/example-7
- source: US6327100B1
- example: Example 7 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 150.3
- f_number: 4.64 to 13.36
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 10 elements and 6
aspheric surfaces. The focal length is 39 to 150.3 mm at f/4.64 to 13.36. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d3 | d13 | d18 |
|---|---|---|---|---|---|
| 1 | 39 | 4.64 | 2 | 7.21914 | 7.12 |
| 2 | 76.1 | 7.72 | 7.23869 | 3.71482 | 25.2 |
| 3 | 150.3 | 13.36 | 9.98634 | 1.61866 | 61.33 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.5724 | 2.95 | 1.48749 / 70.23 | element 1, asphere |
| 2 | -34.2394 | 0.8 | 1.804 / 46.57 | element 2 |
| 3 | 68.0812 | d3 | air |  |
| 4 | -25.0518 | 0.9 | 1.72916 / 54.68 | element 3, asphere |
| 5 | 217.4258 | 1.0371 | air |  |
| 6 | infinity | 0.7778 | air | stop |
| 7 | 20.6537 | 2.45 | 1.6668 / 33.05 | element 4 |
| 8 | -11.0629 | 0.7 | 1.801 / 34.97 | element 5 |
| 9 | -32.9641 | 1.0245 | air | asphere |
| 10 | infinity | 0.7 | air |  |
| 11 | 23.8718 | 1.05 | 1.80518 / 25.42 | element 6 |
| 12 | 10.0663 | 4.341 | 1.48749 / 70.23 | element 7 |
| 13 | -19.1265 | d13 | air | asphere |
| 14 | -9.3791 | 1.1 | 1.7725 / 49.6 | element 8, asphere |
| 15 | -59.0525 | 5 | 1.84666 / 23.78 | element 9 |
| 16 | -15.423 | 0.7777 | air |  |
| 17 | -12.7768 | 1.35 | 1.788 / 47.37 | element 10, asphere |
| 18 | -129.4511 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.1427E-05 | 1.2721E-07 | 1.1644E-09 | 1.5896E-11 |
| 4 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 9 | 0 | -1.7064E-05 | 1.6356E-06 | -1.1806E-07 | 2.9691E-09 |
| 13 | 0 | 1.3428E-04 | -2.2088E-06 | 6.0879E-08 | -9.2974E-10 |
| 14 | 0 | 2.288E-04 | -4.5921E-07 | -2.538E-09 | 1.4377E-10 |
| 17 | 0 | -6.9845E-06 | 4.7047E-07 | 4.2878E-11 | 1.4785E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Example 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.12 | mm | 0.234 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 76.1 | mm | 0.304 | printed | Example 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.2 | mm | 0.4566 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 150.3 | mm | 0.601 | printed | Example 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 61.33 | mm | 0.9018 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent labels the two changing spaces d4 and d10 in its table of the zoom positions, but the
  lens table shows that they are d3 and d13.
- The table was read by an AI from the text of the patent and traced before it was taken.

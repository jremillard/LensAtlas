# Zoom lens, 10 elements, 38.9 to 195.689 mm, f/4.534 to 15.782

- lens: US6327100B1/example-15
- source: US6327100B1
- example: Example 15 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 195.689
- f_number: 4.534 to 15.782
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 10 elements and 8
aspheric surfaces. The focal length is 38.9 to 195.689 mm at f/4.534 to 15.782. The table gives 3
positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d9 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 38.9 | 4.534 | 2 | 1.30395 | 8.39794 | 7.128 |
| 2 | 64 | 7.076 | 4.74993 | 0.7245 | 6.77987 | 19.361 |
| 3 | 195.689 | 15.782 | 18.9016 | 5.9997 | 0.4777 | 52.905 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.3446 | 2.5556 | 1.497 / 81.54 | element 1, asphere |
| 2 | -22.486 | 0.1 | air |  |
| 3 | -20.6652 | 1 | 1.79952 / 42.22 | element 2 |
| 4 | -564.8973 | d4 | air | asphere |
| 5 | -33.0967 | 0.7359 | 1.497 / 81.54 | element 3, asphere |
| 6 | 36.8748 | 1.2417 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 19.2468 | 1.138 | 1.68893 / 31.07 | element 4, asphere |
| 9 | -44.8913 | d9 | air |  |
| 10 | -30.9069 | 0.4 | 1.7859 / 44.2 | element 5 |
| 11 | 7.6437 | 2.5 | 1.48749 / 70.23 | element 6 |
| 12 | -14.2605 | 1.4109 | air | asphere |
| 13 | -67.028 | 3 | 1.497 / 81.54 | element 7 |
| 14 | -8.525 | d14 | air | asphere |
| 15 | -9.2654 | 0.7 | 1.7725 / 49.6 | element 8, asphere |
| 16 | 46.6477 | 0.1 | air |  |
| 17 | 42.131 | 3.4847 | 1.69895 / 30.13 | element 9 |
| 18 | -18.5243 | 3.6777 | air | asphere |
| 19 | -10.3352 | 0.77 | 1.7725 / 49.6 | element 10 |
| 20 | -33.1778 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.7646E-05 | -6.0389E-07 | 7.3423E-09 | -2.084E-10 |
| 4 | 0 | -4.6115E-05 | -4.0388E-07 | 4.7911E-09 | -1.0123E-10 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 8 | 0 | -8.1613E-05 | -4.1056E-07 | 3.373E-08 | -1.1601E-09 |
| 12 | 0 | 1.7833E-04 | 6.3902E-06 | -2.5179E-07 | 1.4001E-08 |
| 14 | 0 | -4.0596E-05 | -2.6173E-06 | 3.9432E-08 | -2.9819E-09 |
| 15 | 0 | 4.4633E-04 | 9.7579E-07 | -2.8289E-08 | 5.0637E-10 |
| 18 | 0 | 1.0316E-04 | 2.8356E-08 | -1.0128E-08 | 4.1695E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | Example 15 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.128 | mm | 0.2334 | printed | Example 15 in text.md |
| f_2 | focal length | position 2 | 64 | mm | 0.256 | printed | Example 15 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 19.361 | mm | 0.384 | printed | Example 15 in text.md |
| f_3 | focal length | position 3 | 195.689 | mm | 0.783 | printed | Example 15 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 52.905 | mm | 1.174134 | printed | Example 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent text labels the radius of surface 5 as r6. The order of the table shows that it is r5.
- The table was read by an AI from the text of the patent and traced before it was taken.

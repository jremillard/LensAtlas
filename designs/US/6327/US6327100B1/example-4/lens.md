# Zoom lens, 9 elements, 38.9 to 150.7 mm, f/4.47 to 13.08

- lens: US6327100B1/example-4
- source: US6327100B1
- example: Example 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 150.7
- f_number: 4.47 to 13.08
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 9 elements and 6
aspheric surfaces. The focal length is 38.9 to 150.7 mm at f/4.47 to 13.08. The table gives 3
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

| position | focal length | F-number | d4 | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 38.9 | 4.47 | 2 | 6.83851 | 7.07 |
| 2 | 76.1 | 7.33 | 7.95476 | 3.06342 | 24.2 |
| 3 | 150.7 | 13.08 | 10.88922 | 0.74148 | 58.81 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.8702 | 2.8 | 1.497 / 81.54 | element 1, asphere |
| 2 | -43.5173 | 0.1 | air |  |
| 3 | -40.0133 | 1 | 1.788 / 47.37 | element 2 |
| 4 | 77.4627 | d4 | air |  |
| 5 | -20.2947 | 0.9 | 1.788 / 47.37 | element 3, asphere |
| 6 | -708.2576 | 0.9891 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 54.5557 | 1.6 | 1.72825 / 28.46 | element 4, asphere |
| 9 | -16.9492 | 2.882 | air |  |
| 10 | 160.0718 | 1.1 | 1.80518 / 25.42 | element 5 |
| 11 | 11.7033 | 4.9188 | 1.48749 / 70.23 | element 6 |
| 12 | -11.6707 | d12 | air | asphere |
| 13 | -9.1737 | 1.1 | 1.788 / 47.37 | element 7, asphere |
| 14 | 2375.0456 | 0.1 | air |  |
| 15 | 165.806 | 5.3 | 1.84666 / 23.78 | element 8 |
| 16 | -17.731 | 1.0407 | air | asphere |
| 17 | -14.7032 | 1.2 | 1.788 / 47.37 | element 9 |
| 18 | -235.7498 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.8195E-06 | 4.004E-08 | 1.4347E-09 | 1.185E-11 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 8 | 0 | -1.0497E-04 | -3.8779E-07 | 2.1987E-08 | -5.9028E-10 |
| 12 | 0 | 3.2108E-05 | -2.8786E-06 | 5.6865E-08 | -6.9948E-10 |
| 13 | 0 | 2.6508E-04 | -1.697E-06 | 1.5329E-08 | 4.0109E-10 |
| 16 | 0 | 3.3397E-05 | -8.045E-07 | 3.9388E-09 | -5.157E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.07 | mm | 0.2334 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 76.1 | mm | 0.304 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 24.2 | mm | 0.4566 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 150.7 | mm | 0.603 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 58.81 | mm | 0.9042 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 10 is 160.0718, the patent text has -160.0718. Only with
  this sign do the printed focal lengths and back focus follow at all three positions.
- Misprint corrected: the term A10 of surface 8 is -5.9028E-10, the text has +5.9028E-10. With the
  minus sign the light meets in one point on the axis at all three positions, with the plus sign it
  misses by up to 6 mm. The similar examples of the patent also have a negative term here.
- The patent labels the two changing spaces d4 and d10 in its table of the zoom positions, but the
  lens table shows that they are d4 and d12.
- The table was read by an AI from the text of the patent and traced before it was taken.

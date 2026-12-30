# Zoom lens, 6 elements, 36.22 to 68.03 mm, f/4.5 to 8.45

- lens: US5995299A/embodiment-2
- source: US5995299A
- example: Second embodiment, TABLE 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.22 to 68.03
- f_number: 4.5 to 8.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact zoom lens system". It has
6 elements and 3 aspheric surfaces. The focal length is 36.22 to 68.03 mm at f/4.5 to 8.45. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d10 | d14 |
|---|---|---|---|---|
| 1 | 36.22 | 4.5 | 7.1873 | 8.4699 |
| 2 | 68.03 | 8.45 | 1.44 | 31.404 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.504 | 1.81 | 1.497 / 81.61 | element 1 |
| 2 | 15.589 | 1.43 | air |  |
| 3 | -88.504 | 0.84 | 1.8475 / 43.03 | element 2, asphere |
| 4 | 6.284 | 0.01 | air |  |
| 5 | 6.284 | 2 | 1.48749 / 70.44 | element 3 |
| 6 | -16.204 | 0.89 | air |  |
| 7 | -12.539 | 1.81 | 1.75211 / 28.21 | element 4 |
| 8 | -8.902 | 1.2 | air |  |
| 9 | infinity | 0.9 | air |  |
| 10 | infinity | d10 | air |  |
| 11 | -26.267 | 2.72 | 1.57309 / 42.59 | element 5 |
| 12 | -12.758 | 3.62 | air | asphere |
| 13 | -7.731 | 0.95 | 1.755 / 52.32 | element 6, asphere |
| 14 | -62.194 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 100 | -2.498859204E-04 | 2.165785814186E-06 | -4.357368236E-08 | 2.446407999E-09 |
| 12 | 0.99213252 | 1.109560274E-04 | -2.590069698E-06 | 1.589761287E-08 | 4.394952094E-10 |
| 13 | -0.53318183 | 1.153374011E-04 | 7.566266274E-07 | -6.237312952E-08 | 4.535111578E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | Second embodiment, TABLE 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.4699 | mm | 0.21732 | printed | Second embodiment, TABLE 3 in text.md |
| f_2 | focal length | position 2 | 68.03 | mm | 0.272 | printed | Second embodiment, TABLE 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 31.404 | mm | 0.40818 | printed | Second embodiment, TABLE 3 in text.md |
| fg1 | focal length of the first lens group, surfaces 1 to 8 |  | 24.85 | mm | 0.199 | printed | TABLE 13 in text.md: f1/fw = 0.6861 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: calculated. The patent prints Ldw/fw and Ldw/LY in table 13; they give LY = 43.26 mm, the
  diagonal of 35 mm film. (The text calls LY the maximum image height.)
- Stop: surfaces 9 and 10 are both plane and in air; the patent names neither.
- The term A6 of surface 3 is printed as -0.2165785814186E-5. Used here with a plus sign. With the
  printed sign the edge of the light misses the focus by 29 mm at the longest focal length, with the
  plus sign by 0.15 mm.
- The flat surface in front of the variable space has no lens; it is probably the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 6 elements, 36.3 to 68.2 mm, f/5.6 to 10.52

- lens: US5995299A/embodiment-1
- source: US5995299A
- example: First embodiment, TABLE 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.3 to 68.2
- f_number: 5.6 to 10.52
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact zoom lens system". It has
6 elements and 3 aspheric surfaces. The focal length is 36.3 to 68.2 mm at f/5.6 to 10.52. The table
gives 2 positions.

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
| 1 | 36.3 | 5.6 | 6.6254 | 7.5239 |
| 2 | 68.2 | 10.52 | 1.42 | 28.93 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.887 | 2 | 1.497 / 81.61 | element 1 |
| 2 | 34.081 | 1.04 | air |  |
| 3 | -54.884 | 1.3013 | 1.883 / 40.8 | element 2, asphere |
| 4 | 5.187 | 0.03 | air |  |
| 5 | 5.223 | 1.84 | 1.48749 / 70.44 | element 3 |
| 6 | -194.43 | 0.18 | air |  |
| 7 | -23.783 | 1.37 | 1.75211 / 26.7 | element 4 |
| 8 | -9.31 | 0.95 | air |  |
| 9 | infinity | 0.9 | air |  |
| 10 | infinity | d10 | air |  |
| 11 | -11.517 | 2.25 | 1.59551 / 39.22 | element 5 |
| 12 | -8.73 | 4.4 | air | asphere |
| 13 | -6.755 | 0.9 | 1.72916 / 54.67 | element 6, asphere |
| 14 | -31.878 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 83.34670923 | -1.816053565E-04 | 7.584823996E-06 | -6.314177143E-07 | 4.289681475E-08 |
| 12 | 0.1069475 | 1.342305619E-04 | -5.05139552E-06 | 4.306722647E-08 | -2.645042034E-11 |
| 13 | -0.58170711 | 1.338778702E-04 | 5.92095959E-07 | -5.496570198E-08 | 5.394800516E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.3 | mm | 0.145 | printed | First embodiment, TABLE 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.5239 | mm | 0.2178 | printed | First embodiment, TABLE 1 in text.md |
| f_2 | focal length | position 2 | 68.2 | mm | 0.273 | printed | First embodiment, TABLE 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 28.93 | mm | 0.4092 | printed | First embodiment, TABLE 1 in text.md |
| fg1 | focal length of the first lens group, surfaces 1 to 8 |  | 24.54 | mm | 0.196 | printed | TABLE 13 in text.md: f1/fw = 0.6760 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: calculated. The patent prints Ldw/fw and Ldw/LY in table 13; they give LY = 43.26 mm, the
  diagonal of 35 mm film. (The text calls LY the maximum image height.)
- Stop: surfaces 9 and 10 are both plane and in air; the patent names neither.
- The flat surface in front of the variable space has no lens; it is probably the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.

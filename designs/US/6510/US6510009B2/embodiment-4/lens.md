# Wide-angle zoom lens for a compact camera, 7 elements, 28.9 to 78.3 mm, f/5.7 to 10.3

- lens: US6510009B2/embodiment-4
- source: US6510009B2
- example: Numerical data 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 78.3
- f_number: 5.7 to 10.3
- half_field_deg: 38.1 to 15.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a compact 35 mm film camera, with a positive group in front and a
negative one behind. 7 elements, 1 aspheric surface. The first element is hollow on both sides,
which gives a field of more than 70 degrees.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 28.9 | 5.7 | 38.1 | 13.16675 | 7.1366 |
| 2 | 46 | 8.5 | 25.8 | 6.70712 | 25.4147 |
| 3 | 78.3 | 10.3 | 15.6 | 2.19181 | 60.0056 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.2912 | 2.9256 | 1.79952 / 42.22 | element 1 |
| 2 | 32.1548 | 0.6573 | air |  |
| 3 | 25.5343 | 2.3 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 29.5368 | 0.4101 | air |  |
| 5 | 39.4901 | 4.4116 | 1.48749 / 70.23 | element 3 |
| 6 | -21.7824 | 0.3 | air |  |
| 7 | 53.9751 | 5.3218 | 1.48749 / 70.23 | element 4 |
| 8 | -13.3 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -227.8759 | 4.0397 | 1.48749 / 70.23 | element 5 |
| 11 | -15.7077 | 0.3 | air |  |
| 12 | -23.593 | 1.1 | 1.69680 / 55.53 | element 6 |
| 13 | -110.2801 | 4.1298 | air |  |
| 14 | -12 | 1.8 | 1.69680 / 55.53 | element 7 |
| 15 | -95.5993 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.7665E-04 | -1.3885E-06 | -6.1087E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.1156 | printed | lens table of Numerical data 4 in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.184 | printed | lens table of Numerical data 4 in text.md |
| f_3 | focal length | position 3 | 78.3 | mm | 0.3132 | printed | lens table of Numerical data 4 in text.md |
| bf_1 | back focal distance | position 1 | 7.13661 | mm | 0.02 | printed | lens table of Numerical data 4 in text.md |
| bf_2 | back focal distance | position 2 | 25.41474 | mm | 0.025 | printed | lens table of Numerical data 4 in text.md |
| bf_3 | back focal distance | position 3 | 60.00558 | mm | 0.06 | printed | lens table of Numerical data 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 227.8759 and 110.2801 for the radii of surfaces 10 and 13. Both lost their minus
  sign (embodiments 3 and 5 have minus signs there). With them all focal lengths and image distances
  agree with the printed ones.
- The table was read by an AI from the text of the patent and traced before it was taken.

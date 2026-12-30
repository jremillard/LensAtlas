# Zoom lens, 15 elements, 24.84 to 82.02 mm, f/3.47 to 4.68

- lens: US6236516B1/example-1
- source: US6236516B1
- example: Example 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.84 to 82.02
- f_number: 3.47 to 4.68
- half_field_deg: 41.05 to 14.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 15 elements and 1 aspheric surface. The focal length is 24.84 to 82.02 mm at f/3.47 to
4.68, with a half field of 41.05 to 14.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d13 | d19 | d20 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.84 | 3.47 | 41.05 | 0.5 | 5.88 | 12.88 | 0.4 | 0.91 | 10.37 | 37.83681 |
| 2 | 50.53 | not given | not given | 16.37 | 7.17 | 5.13 | 2.86 | 4.91 | 3.91 | 44.2884 |
| 3 | 82.02 | 4.68 | 14.8 | 27.88 | 8.63 | 1.26 | 6.22 | 4.91 | 0.55 | 47.62779 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.853 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 51.76 | 6.68 | 1.696797 / 55.5 | element 2 |
| 3 | 236.312 | 0.12 | air |  |
| 4 | 47.155 | 4.95 | 1.696797 / 55.5 | element 3 |
| 5 | 117.353 | d5 | air |  |
| 6 | 65.414 | 1.4 | 1.772499 / 49.6 | element 4 |
| 7 | 16.105 | d7 | air |  |
| 8 | -199.205 | 1 | 1.772499 / 49.6 | element 5, asphere |
| 9 | 19.068 | 1.78 | air |  |
| 10 | 21.697 | 2.75 | 1.805181 / 25.4 | element 6 |
| 11 | 481.337 | 0.53 | air |  |
| 12 | -84.23 | 0.8 | 1.804 / 46.6 | element 7 |
| 13 | 102.399 | d13 | air |  |
| 14 | infinity | 0.2 | air | stop |
| 15 | 23.927 | 0.8 | 1.84666 / 23.8 | element 8 |
| 16 | 15.302 | 3.77 | 1.48749 / 70.2 | element 9 |
| 17 | -60.23 | 0.1 | air |  |
| 18 | 30.012 | 2.18 | 1.712995 / 53.8 | element 10 |
| 19 | -416.888 | d19 | air |  |
| 20 | infinity | d20 | air | flare cutter |
| 21 | -41.554 | 2.41 | 1.84666 / 23.8 | element 11 |
| 22 | -15.258 | 0.19 | air |  |
| 23 | -14.437 | 0.8 | 1.806098 / 41 | element 12 |
| 24 | 141.752 | d24 | air |  |
| 25 | -425.228 | 4.92 | 1.48749 / 70.2 | element 13 |
| 26 | -17.401 | 0.12 | air |  |
| 27 | 62.084 | 3.47 | 1.772499 / 49.6 | element 14 |
| 28 | -46.077 | 1.94 | air |  |
| 29 | -20.614 | 1.1 | 1.846658 / 23.9 | element 15 |
| 30 | -143.561 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 4.49838E-06 | -1.81594E-07 | 5.9476E-09 | -9.53007E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.84 | mm | 0.0994 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 50.53 | mm | 0.202 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 82.02 | mm | 0.328 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: d7 at the short end is printed as 5.38 and taken as 5.88. The printed 24.84
  then follows; the other two positions are exact as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

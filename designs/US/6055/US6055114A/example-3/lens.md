# Zoom lens, 16 elements, 28.8 to 194 mm, f/2.9

- lens: US6055114A/example-3
- source: US6055114A
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 2.9
- half_field_deg: 37.8 to 6.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens optical system". It has 16 elements and
2 aspheric surfaces. The focal length is 28.8 to 194 mm at f/2.9, with a half field of 37.8 to 6.12
degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.9 | 37.795 | 1.5 | 5.8385 | 50.3627 | 35.6896 | 3.0657 | 37.999167 |
| 2 | 70 | 2.9 | 16.525 | 23.687 | 7.3082 | 22.567 | 13.1134 | 4.3377 | 59.303378 |
| 3 | 140 | 2.9 | 8.46 | 40.9809 | 8.3922 | 9.4694 | 4.6612 | 4.8016 | 67.291519 |
| 4 | 194 | 2.9 | 6.125 | 46.9308 | 11.7638 | 1.75 | 1.4 | 4.3599 | 70.993853 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 176.1773 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | 81.5336 | 1 | air |  |
| 3 | 80.8687 | 10.5 | 1.62041 / 60.35 | element 2 |
| 4 | -557.5412 | 0.1 | air |  |
| 5 | 68.7958 | 6.45 | 1.6968 / 55.48 | element 3 |
| 6 | 199.5057 | d6 | air |  |
| 7 | 637.6892 | 1.2 | 1.81474 / 37.03 | element 4, asphere |
| 8 | 31.2514 | 7.95 | air |  |
| 9 | -144.5846 | 0.9 | 1.835 / 42.97 | element 5 |
| 10 | 48.1839 | 5.3 | 1.84666 / 23.83 | element 6 |
| 11 | -163.1988 | d11 | air |  |
| 12 | -49.7238 | 1 | 1.6228 / 56.93 | element 7 |
| 13 | 48.0796 | 3.3 | 1.84666 / 23.83 | element 8 |
| 14 | 161.055 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 68.3778 | 4 | 1.49782 / 82.52 | element 9 |
| 17 | -427.0582 | 0.1 | air |  |
| 18 | 77.6111 | 6.95 | 1.49782 / 82.52 | element 10 |
| 19 | -52.13 | 1 | 1.835 / 42.97 | element 11 |
| 20 | -232.343 | d20 | air |  |
| 21 | 61.606 | 4.5 | 1.6516 / 58.44 | element 12, asphere |
| 22 | -243.749 | 7.7 | air |  |
| 23 | 65.9685 | 12 | 1.49782 / 82.52 | element 13 |
| 24 | -42.5379 | 0.1 | air |  |
| 25 | -156.0129 | 1 | 1.8061 / 33.27 | element 14 |
| 26 | 30.7964 | 5 | air |  |
| 27 | 110.4314 | 4.55 | 1.7495 / 35.04 | element 15 |
| 28 | -72.1558 | d28 | air |  |
| 29 | -38.2808 | 1 | 1.835 / 42.97 | element 16 |
| 30 | -62.4862 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 6.4504 | 9.6024E-07 | -7.9377E-10 | 7.8654E-13 | -8.1659E-16 |
| 21 | 0.6361 | -4.1469E-06 | -2.5884E-09 | 5.3038E-13 | -8.1659E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9997 | mm | 0.152 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.3036 | mm | 0.237 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.2917 | mm | 0.269 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 194 | mm | 0.776 | printed | lens table of Example 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 70.9942 | mm | 0.284 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

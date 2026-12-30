# Zoom lens, 10 elements, 5.943 to 16.81 mm, f/2.78 to 4.94

- lens: US7164543B2/example-2
- source: US7164543B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.943 to 16.81
- f_number: 2.78 to 4.94
- half_field_deg: 33.99 to 12.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 10 elements and 2
aspheric surfaces. The focal length is 5.943 to 16.81 mm at f/2.78 to 4.94, with a half field of
33.99 to 12.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 5.9431 | 2.77502 | 33.99081 | 13.36848 | 1.20001 | 3.77787 | 0.606674 |
| 2 | 10 | 3.63789 | 20.39508 | 6.13267 | 7.37871 | 4.83497 | 0.606921 |
| 3 | 16.81 | 4.94498 | 12.21346 | 1.2 | 1.20001 | 15.94635 | 0.607237 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.2386 | 0.8 | 1.882997 / 40.76 | element 1 |
| 2 | 5.9551 | 1.6 | air |  |
| 3 | infinity | 7.5 | 1.882997 / 40.76 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | -31.3479 | 0.8 | 1.882997 / 40.76 | element 2 |
| 6 | 16.1389 | 1.6 | 1.79491 / 25.62 | element 3 |
| 7 | -24.1994 | d7 | air | asphere |
| 8 | infinity | 0.2 | air | stop |
| 9 | 6.2196 | 1.9 | 1.589129 / 61.25 | element 4, asphere |
| 10 | 165.2149 | 0.6 | air |  |
| 11 | 11.7521 | 1.1 | 1.84666 / 23.78 | element 5 |
| 12 | 5.5828 | 0.9 | air |  |
| 13 | 40.2427 | 1.3 | 1.696797 / 55.53 | element 6 |
| 14 | -24.8864 | d14 | air |  |
| 15 | 11.1489 | 1.3 | 1.496999 / 81.54 | element 7 |
| 16 | 25.9685 | 0.2 | air |  |
| 17 | 9.9685 | 2.5 | 1.84666 / 23.78 | element 8 |
| 18 | 6.9094 | d18 | air |  |
| 19 | 11.8715 | 0.8 | 1.882997 / 40.76 | element 9 |
| 20 | 7.4982 | 1.8 | air |  |
| 21 | 15.5832 | 1.7 | 1.696797 / 55.53 | element 10 |
| 22 | -23.5742 | 0.5 | air |  |
| 23 | infinity | 1.66 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 1.1743 | -1.3249E-04 | -4.7665E-06 | 2.9209E-07 | -1.1127E-08 |
| 9 | -0.3336 | -1.877E-04 | -1.395E-06 | -3.0304E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9431 | mm | 0.0238 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.60629 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.04 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.60629 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 16.81 | mm | 0.0672 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.60629 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Zoom lens, 12 elements, 25.3 to 99.8 mm, f/4.66 to 5.74

- lens: US5768029A/example-2
- source: US5768029A
- example: Example 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.3 to 99.8
- f_number: 4.66 to 5.74
- half_field_deg: 35.79 to 9.47
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a 35 mm single-lens reflex camera, 25.3 to 99.8 mm. The groups are
positive, negative, positive and positive; all of them move. Two surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 25.3 | 4.66 | 35.79 | 1 | 18.9434 | 4.3238 | 31.988 |
| 2 | 50 | 5.2 | 18.48 | 14.694 | 8.4253 | 2.0731 | 46.041 |
| 3 | 99.8 | 5.74 | 9.47 | 31.3743 | 1.3056 | 1 | 60.285 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.4 | 1.84666 / 23.78 | element 1 |
| 2 | 115.3975 | 4.856 | 1.6968 / 55.53 | element 2 |
| 3 | -172.0825 | 0.2 | air |  |
| 4 | 49.7631 | 3.81 | 1.6968 / 55.53 | element 3 |
| 5 | 111.1101 | d5 | air |  |
| 6 | 78.9502 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 16.1844 | 6.586 | air |  |
| 8 | -22.881 | 1.2 | 1.7725 / 49.6 | element 5 |
| 9 | 51.3956 | 0.2 | air |  |
| 10 | 39.9198 | 2.484 | 1.84666 / 23.78 | element 6 |
| 11 | -66.3029 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 23.2661 | 2.775 | 1.60311 / 60.7 | element 7, asphere |
| 14 | -240.7362 | 0.2 | air |  |
| 15 | 21.8362 | 2.674 | 1.497 / 81.61 | element 8 |
| 16 | 868.045 | 2.241 | air |  |
| 17 | -20.5162 | 1.2 | 1.80518 / 25.43 | element 9 |
| 18 | -127.4413 | d18 | air |  |
| 19 | 45.4069 | 3.074 | 1.67003 / 47.25 | element 10 |
| 20 | -28.783 | 3.494 | air |  |
| 21 | 110.1787 | 1.2 | 1.7859 / 44.19 | element 11, asphere |
| 22 | 20.1863 | 0.282 | air |  |
| 23 | 16.0292 | 1.992 | 1.48749 / 70.21 | element 12 |
| 24 | 22.0705 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 1.4917E-05 | 2.7749E-08 | 8.7978E-10 | -3.9144E-12 |
| 21 | 0 | -6.9985E-05 | -3.2036E-07 | 1.4339E-09 | -2.2565E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.3 | mm | 0.101 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 31.988 | mm | 0.1518 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 46.041 | mm | 0.3 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 99.8 | mm | 0.399 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 60.285 | mm | 0.5988 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A6 of surface 21 is printed as -0.22036 x 10^-6, the same digits as in example 1; -0.32036 x 10^-6
  is used: with it the light spots at all three positions and all heights of the picture are as
  small as in the other examples, with the printed number they are about 20 times wider.
- The patent prints n5 = 1.75250 with Abbe number 49.60. The same glass is 1.77250 everywhere else,
  and with 1.77250 all focal lengths and image distances agree. Read as 1.77250.
- The diagonal of the picture is 34.6 mm (told in the text).
- The table was read by an AI from the text of the patent and traced before it was taken.

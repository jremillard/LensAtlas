# Zoom lens, 16 elements, 7.338 to 74.688 mm, f/2.8 to 3.5

- lens: US6825989B2/example-11
- source: US6825989B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.338 to 74.688
- f_number: 2.8 to 3.5
- half_field_deg: 38.12 to 4.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 16 elements and 3 aspheric
surfaces. The focal length is 7.338 to 74.688 mm at f/2.8 to 3.5, with a half field of 38.12 to 4.08
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d22 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.33845 | 2.8 | 38.12 | 1.36006 | 54.2637 | 17.41698 | 1.5 | 6.8564 | 4.4602 |
| 2 | 13.10321 | 3.1859 | not given | 12.6403 | 25.04693 | 12.1421 | 4.1498 | 7.47895 | 7.59229 |
| 3 | 23.2894 | 3.5 | 13.01 | 31.07482 | 11.10499 | 8.86214 | 6.85803 | 6.17972 | 8.3831 |
| 4 | 38.89145 | 3.5 | not given | 48.17964 | 5.19824 | 6.81538 | 9.34039 | 5.74352 | 9.82468 |
| 5 | 74.68837 | 3.5 | 4.08 | 61.33273 | 1.70314 | 1.02608 | 16.90092 | 6.81559 | 5.356 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.8312 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 63.9685 | 0.0006 | air |  |
| 3 | 64.1053 | 9.1675 | 1.497 / 81.54 | element 2 |
| 4 | 479.8472 | 0.2 | air |  |
| 5 | 75.2405 | 6.4325 | 1.60311 / 60.64 | element 3 |
| 6 | 342.9922 | d6 | air |  |
| 7 | 959.9708 | 1.8 | 1.816 / 46.62 | element 4 |
| 8 | 18.8418 | 5.38 | air |  |
| 9 | -472.5238 | 1.1 | 1.734 / 51.47 | element 5 |
| 10 | 28.939 | 5.9081 | air |  |
| 11 | -29.2098 | 1.2 | 1.713 / 53.87 | element 6 |
| 12 | 100.546 | 0.15 | air |  |
| 13 | 49.3222 | 7.5695 | 1.6398 / 34.46 | element 7 |
| 14 | -24.681 | d14 | air | asphere |
| 15 | 1133.4292 | 1.2 | 1.78472 / 25.68 | element 8 |
| 16 | 106.5968 | 0.25 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 20.1552 | 5.1 | 1.497 / 81.54 | element 9, asphere |
| 19 | -94.7419 | 0.1774 | air |  |
| 20 | 36.0051 | 1.141 | 1.8044 / 39.59 | element 10 |
| 21 | 13.5064 | 5.5328 | 1.60311 / 60.64 | element 11 |
| 22 | -1129.4923 | d22 | air |  |
| 23 | -72.5596 | 0.9 | 1.51633 / 64.14 | element 12 |
| 24 | 11.8049 | 2.9338 | 1.84666 / 23.78 | element 13 |
| 25 | 16.8009 | d25 | air |  |
| 26 | 91.9126 | 2.9663 | 1.497 / 81.54 | element 14 |
| 27 | -29.0231 | 0.15 | air | asphere |
| 28 | 48.8627 | 5.1022 | 1.60311 / 60.64 | element 15 |
| 29 | -13.3197 | 0.85 | 1.84666 / 23.78 | element 16 |
| 30 | -48.0006 | d30 | air |  |
| 31 | infinity | 16 | 1.51633 / 64.14 |  |
| 32 | infinity | 1 | air |  |
| 33 | infinity | 2.6 | 1.54771 / 62.84 |  |
| 34 | infinity | 1 | air |  |
| 35 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 36 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -8.955E-09 | 8.4748E-09 | 1.6761E-11 |
| 18 | 0 | -1.7592E-05 | 4.4455E-09 | -1.3451E-10 |
| 27 | 0 | -1.4716E-06 | 1.5442E-09 | -2.3629E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.33845 | mm | 0.0294 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 13.10321 | mm | 0.0524 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 23.2894 | mm | 0.0932 | printed | lens table of Example 11 in text.md |
| f_4 | focal length | position 4 | 38.89145 | mm | 0.156 | printed | lens table of Example 11 in text.md |
| f_5 | focal length | position 5 | 74.68837 | mm | 0.299 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed spaces of positions 2 and 4 give the printed focal length, but the image does not lie
  in the same plane as at positions 1, 3 and 5. The last of these spaces is probably misprinted
  there.
- The Abbe number of surface 21 is printed as 30.64. The glass with index 1.60311 has 60.64, and the
  same lens in US7116487B2 prints 60.64, so this is used.

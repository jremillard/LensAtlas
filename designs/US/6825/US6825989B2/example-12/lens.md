# Zoom lens, 16 elements, 7.353 to 74.688 mm, f/2.8 to 3.5

- lens: US6825989B2/example-12
- source: US6825989B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.353 to 74.688
- f_number: 2.8 to 3.5
- half_field_deg: 38.09 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 16 elements and 3 aspheric
surfaces. The focal length is 7.353 to 74.688 mm at f/2.8 to 3.5, with a half field of 38.09 to 4.1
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
| 1 | 7.35253 | 2.8 | 38.09 | 1.36006 | 52.40573 | 17.47445 | 1.5 | 6.18879 | 1.19155 |
| 2 | 13.14155 | 3.1943 | not given | 12.88245 | 25.29926 | 12.09215 | 3.82243 | 6.989 | 7.72421 |
| 3 | 23.30044 | 3.5 | 13.06 | 31.00495 | 11.47801 | 9.07829 | 6.29079 | 5.58223 | 5.356 |
| 4 | 40.5897 | 3.5 | not given | 49.05687 | 5.29211 | 6.89688 | 8.7222 | 5.3426 | 9.5272 |
| 5 | 74.68803 | 3.5 | 4.1 | 59.99418 | 1.70314 | 1.02608 | 16.22424 | 5.88322 | 3.221 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.2399 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 60.0259 | 0.1 | air |  |
| 3 | 60.6829 | 7.75 | 1.497 / 81.54 | element 2 |
| 4 | 307.4605 | 0.2 | air |  |
| 5 | 72.7643 | 5.85 | 1.60311 / 60.64 | element 3 |
| 6 | 328.6935 | d6 | air |  |
| 7 | 266.6699 | 1.8 | 1.816 / 46.62 | element 4 |
| 8 | 18.3068 | 6.0269 | air |  |
| 9 | -91.9091 | 1.1 | 1.734 / 51.47 | element 5 |
| 10 | 31.9296 | 5.1735 | air |  |
| 11 | -33.4696 | 1.2 | 1.713 / 53.87 | element 6, asphere |
| 12 | 13870 | 0.15 | air |  |
| 13 | 76.1645 | 6.2143 | 1.69895 / 30.13 | element 7 |
| 14 | -29.0944 | d14 | air |  |
| 15 | -256.8086 | 1 | 1.78472 / 25.68 | element 8 |
| 16 | 217.761 | 0.203 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 19.341 | 5.5508 | 1.497 / 81.54 | element 9, asphere |
| 19 | -61.9647 | 0.1774 | air |  |
| 20 | 28.8671 | 1.141 | 1.8044 / 39.59 | element 10 |
| 21 | 13.5945 | 5.8 | 1.497 / 81.54 | element 11 |
| 22 | 5392.6719 | d22 | air |  |
| 23 | -154.678 | 0.9 | 1.51633 / 64.14 | element 12 |
| 24 | 11.7076 | 3.6031 | 1.84666 / 23.78 | element 13 |
| 25 | 15.0847 | d25 | air |  |
| 26 | 50.4757 | 3.2775 | 1.497 / 81.54 | element 14 |
| 27 | -50.8313 | 0.15 | air | asphere |
| 28 | 45.8348 | 5.5505 | 1.60311 / 60.64 | element 15 |
| 29 | -13.2011 | 0.85 | 1.84666 / 23.78 | element 16 |
| 30 | -38.4178 | d30 | air |  |
| 31 | infinity | 16 | 1.51633 / 64.14 |  |
| 32 | infinity | 1 | air |  |
| 33 | infinity | 2.6 | 1.54771 / 62.84 |  |
| 34 | infinity | 1 | air |  |
| 35 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 36 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 2.1955E-06 | 7.9776E-10 | 4.2465E-12 |
| 18 | 0 | -2.2173E-05 | -5.2442E-10 | -1.3172E-10 |
| 27 | 0 | -4.3385E-06 | -5.8507E-09 | -3.8312E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.35253 | mm | 0.0294 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 13.14155 | mm | 0.0526 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 23.30044 | mm | 0.0932 | printed | lens table of Example 12 in text.md |
| f_4 | focal length | position 4 | 40.5897 | mm | 0.162 | printed | lens table of Example 12 in text.md |
| f_5 | focal length | position 5 | 74.68803 | mm | 0.299 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed spaces of positions 2 and 4 give the printed focal length, but the image does not lie
  in the same plane as at positions 1, 3 and 5. The last of these spaces is probably misprinted
  there.

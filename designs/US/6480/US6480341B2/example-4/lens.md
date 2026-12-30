# Zoom lens, 9 elements, 25.1996 to 66.4955 mm, f/4.1 to 7.5

- lens: US6480341B2/example-4
- source: US6480341B2
- example: Example 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 25.1996 to 66.4955
- f_number: 4.1 to 7.5
- half_field_deg: 41.615 to 17.605
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 9
elements and 4 aspheric surfaces. The focal length is 25.1996 to 66.4955 mm at f/4.1 to 7.5, with a
half field of 41.615 to 17.605 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 25.1996 | 4.1 | 41.615 | 2.6181 | 2.0702 | 6.1747 | 7.3743 |
| 2 | 37.999 | 5.46 | 29.325 | 5.9393 | 1.4874 | 3.0507 | 17.7474 |
| 3 | 49.9976 | 6.39 | 22.93 | 9.2998 | 0.9949 | 1.6591 | 26.0941 |
| 4 | 66.4955 | 7.5 | 17.605 | 13.0948 | 0.4 | 0.6 | 36.3017 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -348.2231 | 0.9 | 1.84666 / 23.83 | element 1 |
| 2 | 99.6503 | 0.1 | air |  |
| 3 | 27.0051 | 2.25 | 1.5168 / 64.2 | element 2 |
| 4 | -236.9442 | d4 | air |  |
| 5 | -22.0736 | 0.8 | 1.7433 / 49.23 | element 3, asphere |
| 6 | 12.4558 | 0.45 | air |  |
| 7 | 12.6126 | 1.5 | 1.80518 / 25.46 | element 4 |
| 8 | 29.9444 | d8 | air |  |
| 9 | infinity | 0.85 | air | stop |
| 10 | 13.6986 | 1.5 | 1.76182 / 26.55 | element 5 |
| 11 | 7.8645 | 4 | 1.755 / 52.32 | element 6 |
| 12 | 41.627 | 0.9 | air |  |
| 13 | 16.2878 | 3.3 | 1.5168 / 64.2 | element 7 |
| 14 | -21.2845 | d14 | air | asphere |
| 15 | -28.5714 | 2.6 | 1.68893 / 31.16 | element 8, asphere |
| 16 | -24.2733 | 4.45 | air | asphere |
| 17 | -9.7033 | 1 | 1.755 / 52.32 | element 9 |
| 18 | -53.0382 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.8008E-05 | 7.4144E-07 | -7.0982E-08 | 1.5777E-09 |
| 14 | 0 | 2.9057E-04 | 7.6385E-08 | 2.1196E-08 | -2.1511E-10 |
| 15 | -5 | 1.1526E-04 | 3.1332E-06 | -6.3442E-08 | 3.6081E-10 |
| 16 | 0 | 3.8229E-05 | 3.3205E-06 | -4.1121E-08 | 1.0853E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.1996 | mm | 0.101 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.3743 | mm | 0.1511976 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 37.999 | mm | 0.152 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 17.7474 | mm | 0.227994 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 49.9976 | mm | 0.2 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 26.0941 | mm | 0.2999856 | printed | Example 4 in text.md |
| f_4 | focal length | position 4 | 66.4955 | mm | 0.266 | printed | Example 4 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 36.3017 | mm | 0.398973 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: C8 (A8) of surface 15 is printed as -3.3442 x 10^-8, the same number as in
  example 3, and taken as -6.3442 x 10^-8. With this one digit the light is eleven times as sharp
  over the field at all four positions. The digits behind the first are not certain.
- The table was read by an AI from the text of the patent and traced before it was taken.

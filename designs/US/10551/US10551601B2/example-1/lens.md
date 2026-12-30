# Zoom lens, 10 elements, 1 to 2.77 mm, f/3.39 to 5.96

- lens: US10551601B2/example-1
- source: US10551601B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.77
- f_number: 3.39 to 5.96
- half_field_deg: 43.1 to 17.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and a manufacturing
method of the zoom lens". It has 10 elements and 5 aspheric surfaces. The focal length is 1 to 2.77
mm at f/3.39 to 5.96, with a half field of 43.1 to 17.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.39 | 43.1 | 1.85061 | 0.4329 | 0.47104 | 0.38777 |
| 2 | 1.53 | 4.15 | 30.4 | 0.91855 | 0.40719 | 0.70238 | 0.69622 |
| 3 | 2.77 | 5.96 | 17.9 | 0.13347 | 0.34254 | 1.28429 | 1.4721 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7607 | 0.0859 | 1.8061 / 40.74 | element 1 |
| 2 | 0.7655 | 0.5706 | air | asphere |
| 3 | -5.988 | 0.0675 | 1.58913 / 61.22 | element 2 |
| 4 | 7.5124 | 0.0123 | air |  |
| 5 | 1.7607 | 0.2147 | 1.80809 / 22.74 | element 3 |
| 6 | 5.0958 | d6 | air |  |
| 7 | 0.8712 | 0.1718 | 1.58913 / 61.2 | element 4, asphere |
| 8 | -7.6237 | 0.0123 | air | asphere |
| 9 | infinity | 0.135 | air | stop |
| 10 | 0.8747 | 0.227 | 1.52249 / 59.21 | element 5 |
| 11 | -1.9759 | 0.0491 | 1.801 / 34.92 | element 6 |
| 12 | 0.6513 | 0.0982 | air |  |
| 13 | 4.908 | 0.092 | 1.58913 / 61.2 | element 7 |
| 14 | -8.9252 | 0.0307 | air | asphere |
| 15 | 4.908 | 0.135 | 1.48749 / 70.31 | element 8 |
| 16 | -2.165 | d16 | air |  |
| 17 | 6.135 | 0.0613 | 1.58913 / 61.22 | element 9 |
| 18 | 2.1027 | d18 | air |  |
| 19 | 3.0675 | 0.1595 | 1.58913 / 61.2 | element 10, asphere |
| 20 | 8.9701 | d20 | air |  |
| 21 | infinity | 0.0429 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.092 | air |  |
| 23 | infinity | 0.0429 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.0307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.4448 | 1.82699E-02 | 4.51869E-02 |
| 7 | -0.7748 | 4.23003E-02 | 3.15591E-02 |
| 8 | 0 | -7.49496E-03 | 0 |
| 14 | 0 | 7.27866E-02 | 0 |
| 19 | 0 | -1.58968E-03 | 1.35218E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.57 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.1 deg, position 1 | 0.89 | mm | 0.0178 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.53 | mm | 0.00612 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.88 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 2.77 | mm | 0.0111 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.65 | mm | 0.0066 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

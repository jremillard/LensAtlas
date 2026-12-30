# Zoom lens, 7 elements, 39.897 to 114.0025 mm, f/5.77 to 12

- lens: US6333822B1/example-1
- source: US6333822B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 39.897 to 114.0025
- f_number: 5.77 to 12
- half_field_deg: 27.685 to 10.47
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 39.897 to 114.0025 mm at f/5.77 to 12, with a
half field of 27.685 to 10.47 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.897 | 5.77 | 27.685 | 1.3 | 13.1199 | 11.3193 |
| 2 | 55.3185 | 7.55 | 20.545 | 3.1053 | 8.9428 | 22.3767 |
| 3 | 68.2946 | 8.83 | 16.995 | 4.7499 | 6.5599 | 31.0278 |
| 4 | 81.6337 | 9.94 | 14.405 | 6.4316 | 4.629 | 39.3686 |
| 5 | 96.135 | 10.96 | 12.34 | 8.1998 | 2.8716 | 47.8661 |
| 6 | 114.0025 | 12 | 10.47 | 10.2648 | 1 | 57.6094 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.9665 | 2.8 | 1.497 / 81.61 | element 1 |
| 2 | -39.06 | 0.8 | 1.72825 / 28.46 | element 2 |
| 3 | -88.242 | d3 | air |  |
| 4 | -15.969 | 0.8 | 1.804 / 46.58 | element 3 |
| 5 | 40.09 | 1.7 | 1.62004 / 36.26 | element 4 |
| 6 | -87.7678 | 2.8 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 28.5112 | 2 | 1.5145 / 63.05 | element 5 |
| 9 | -13.4581 | d9 | air | asphere |
| 10 | -53.0174 | 2.1 | 1.68649 / 30.9 | element 6, asphere |
| 11 | -27.0855 | 4.1 | air | asphere |
| 12 | -9.8404 | 1 | 1.7725 / 52.32 | element 7 |
| 13 | -54.2614 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1.1752 | 2.2259E-05 | 8.0907E-07 | -3.197E-08 | 1.3268E-10 |
| 10 | -0.6305 | 5.4725E-05 | 1.6955E-06 | -4.0319E-08 | 1.895E-10 |
| 11 | 7.3423 | 2.4363E-05 | 2.1095E-06 | -4.2466E-08 | 1.805E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.897 | mm | 0.16 | printed | Example 1, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.3193 | mm | 0.239382 | printed | Example 1, in text.md |
| f_2 | focal length | position 2 | 55.3185 | mm | 0.221 | printed | Example 1, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 22.3767 | mm | 0.331911 | printed | Example 1, in text.md |
| f_3 | focal length | position 3 | 68.2946 | mm | 0.273 | printed | Example 1, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 31.0278 | mm | 0.4097676 | printed | Example 1, in text.md |
| f_4 | focal length | position 4 | 81.6337 | mm | 0.327 | printed | Example 1, in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 39.3686 | mm | 0.4898022 | printed | Example 1, in text.md |
| f_5 | focal length | position 5 | 96.135 | mm | 0.385 | printed | Example 1, in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 47.8661 | mm | 0.57681 | printed | Example 1, in text.md |
| f_6 | focal length | position 6 | 114.0025 | mm | 0.456 | printed | Example 1, in text.md |
| bf_6 | paraxial focus from the last surface | position 6 | 57.6094 | mm | 0.684015 | printed | Example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** the refractive index of surface 12 is printed as 1.75500. With 1.77250 all
  six printed focal lengths and image distances come out to five digits. The printed Abbe number,
  52.32, belongs to 1.75500.
- **Misprint corrected:** the patent names surfaces 8, 11 and 12 as the aspheric ones. That is right
  for examples 2 and 3, which have one surface more in front. Here they are surfaces 9, 10 and 11:
  of all ways to place the three columns only this one gives a sharp picture on the axis at every
  position (0.05 instead of 4 mm at 39.9 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.

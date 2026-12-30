# Zoom lens, 15 elements, 14.2 to 147 mm, f/4.1 to 5.8

- lens: US8432621B2/example-4
- source: US8432621B2
- example: Example 4, in text.md
- type: camera lens, zoom
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.207 to 147.039
- f_number: 4.081 to 5.772
- half_field_deg: 38.842 to 4.2735
- wavelength_um: 0.5876
- reading: AI

## Description

A camera zoom lens by Olympus with a range of ten times. The group with the diaphragm moves on its
own.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d16 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.207 | 4.081 | 38.842 | 0.6 | 3.26 | 12.323 | 5.994 | 4.96 | 12.756 |
| 2 | 46.091 | 5.624 | 13.446 | 21.159 | 3.185 | 6.829 | 0.991 | 2.161 | 34.027 |
| 3 | 147.039 | 5.772 | 4.2735 | 43.868 | 5.982 | 1.149 | 0.799 | 1.518 | 45.85 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.2593 | 2.1 | 1.80000 / 29.84 | element 1 |
| 2 | 41.7732 | 0.3 | air |  |
| 3 | 41.5394 | 6.3206 | 1.49700 / 81.54 | element 2 |
| 4 | 367.6522 | 0.15 | air |  |
| 5 | 49.0114 | 5.917 | 1.61800 / 63.33 | element 3 |
| 6 | 255.3981 | d6 | air |  |
| 7 | -712.1362 | 1.2 | 1.80610 / 40.73 | element 4, asphere |
| 8 | 12.8567 | 5.49 | air | asphere |
| 9 | -42.6572 | 0.9 | 1.80610 / 40.92 | element 5 |
| 10 | 52.642 | 0.15 | air |  |
| 11 | 24.5855 | 3.5412 | 1.80518 / 25.42 | element 6 |
| 12 | -34.6051 | d12 | air |  |
| 13 | -16.8682 | 0.8282 | 1.63387 / 23.38 | element 7, asphere |
| 14 | -11.7928 | 0.4828 | 1.69680 / 55.53 | element 8 |
| 15 | -1039.5859 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 23.6715 | 2.5462 | 1.58913 / 61.25 | element 9, asphere |
| 18 | -345.0074 | 0.15 | air | asphere |
| 19 | 29.8228 | 3.7398 | 1.61800 / 63.33 | element 10 |
| 20 | -21.7204 | 0.9 | 1.90366 / 31.32 | element 11 |
| 21 | 426.003 | d21 | air |  |
| 22 | 23.6775 | 9.1857 | 1.49700 / 81.61 | element 12, asphere |
| 23 | -26.2454 | 5.38 | air | asphere |
| 24 | -35.2548 | 4.2102 | 1.53172 / 48.84 | element 13, asphere |
| 25 | -15.9375 | 1.2 | 1.88300 / 40.76 | element 14 |
| 26 | -142.0182 | 2.4001 | 1.69895 / 30.13 | element 15 |
| 27 | -76.7288 | d27 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 | filter |
| 29 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 3503.619 | 2.22237E-05 | -1.48836E-07 | 5.2866E-10 | 0 |
| 8 | -0.703 | 4.6603E-05 | 4.22907E-08 | -3.86806E-10 | 0 |
| 13 | 0 | 5.20241E-06 | 0 | 0 | 0 |
| 17 | -1.778 | 2.59794E-06 | -1.2856E-06 | 2.15979E-08 | -3.30605E-10 |
| 18 | 2.121 | -2.78535E-06 | -1.28323E-06 | 1.82728E-08 | -2.87151E-10 |
| 22 | 2.674 | -5.45062E-07 | 5.23355E-08 | 9.02022E-11 | 5.93812E-12 |
| 23 | -0.781 | 1.04515E-04 | 2.02837E-07 | 1.85174E-09 | 2.16516E-11 |
| 24 | 0 | 2.92421E-06 | -2.71302E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.207 | mm | 0.0568 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 46.091 | mm | 0.184 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 147.039 | mm | 0.588 | printed | lens table of Example 4 in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 0.745 | mm | 0.00298 | printed | last thickness |
| im_2 | paraxial image distance from the last surface | position 2 | 0.745 | mm | 0.0069 | printed | last thickness |
| im_3 | paraxial image distance from the last surface | position 3 | 0.745 | mm | 0.0096 | printed | last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading of one aspheric block says surface 6. It is read as surface 7, which has the asterisk
  of an aspheric surface in the table. As printed, light on the axis is blurred over 2 mm or misses
  a face; read this way all fields are sharp.
- The space d16 behind the stop is printed for the short end only (5.9940). The other two are worked
  out from the printed total length, which counts the filter plate as air. The same sum gives the
  printed value at the short end.
- The table was read by an AI from the text of the patent and traced before it was taken.

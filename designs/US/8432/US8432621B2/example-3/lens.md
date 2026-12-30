# Zoom lens, 15 elements, 14.2 to 147 mm, f/4.1 to 5.8

- lens: US8432621B2/example-3
- source: US8432621B2
- example: Example 3, in text.md
- type: camera lens, zoom
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.2 to 146.868
- f_number: 4.081 to 5.772
- half_field_deg: 38.8385 to 4.278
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
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d15 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.2 | 4.081 | 38.8385 | 0.6 | 3.279 | 12.542 | 5.6292 | 4.907 | 12.926 |
| 2 | 46.132 | 5.624 | 13.445 | 21.256 | 2.862 | 6.568 | 1.3502 | 2.237 | 34.071 |
| 3 | 146.868 | 5.772 | 4.278 | 43.361 | 5.858 | 1.206 | 0.8502 | 1.492 | 46.393 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.2639 | 2.1 | 1.80000 / 29.84 | element 1 |
| 2 | 41.2944 | 6.4532 | 1.49700 / 81.54 | element 2 |
| 3 | 296.9163 | 0.15 | air |  |
| 4 | 46.7013 | 5.2826 | 1.61800 / 63.33 | element 3 |
| 5 | 266.4079 | d5 | air |  |
| 6 | 4838.2155 | 1.2 | 1.80610 / 40.73 | element 4, asphere |
| 7 | 13.1344 | 5.49 | air | asphere |
| 8 | -39.1369 | 0.9 | 1.80610 / 40.92 | element 5 |
| 9 | 49.4738 | 0.15 | air |  |
| 10 | 24.7428 | 3.4696 | 1.80518 / 25.42 | element 6 |
| 11 | -34.868 | d11 | air |  |
| 12 | -16.8921 | 0.8678 | 1.63387 / 23.38 | element 7, asphere |
| 13 | -11.6019 | 0.7543 | 1.69680 / 55.53 | element 8 |
| 14 | -990.2231 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 24.0601 | 2.5783 | 1.58913 / 61.25 | element 9, asphere |
| 17 | -356.0431 | 0.15 | air | asphere |
| 18 | 30.1941 | 4.1848 | 1.61800 / 63.33 | element 10 |
| 19 | -22.8766 | 0.9 | 1.90366 / 31.32 | element 11 |
| 20 | 397.4948 | d20 | air |  |
| 21 | 23.2483 | 9.44 | 1.49700 / 81.61 | element 12, asphere |
| 22 | -26.7076 | 5.38 | air | asphere |
| 23 | -36.608 | 4.0195 | 1.53172 / 48.84 | element 13 |
| 24 | -16.1292 | 1.2 | 1.88300 / 40.76 | element 14 |
| 25 | -143.5063 | 2.4285 | 1.69895 / 30.13 | element 15 |
| 26 | -81.5548 | d26 | air |  |
| 27 | infinity | 4 | 1.51633 / 64.14 | filter |
| 28 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 75074.254 | 4.90169E-05 | -5.79896E-07 | 3.24726E-09 | -7.40253E-12 |
| 7 | -0.625 | 7.80556E-05 | -3.33202E-07 | -5.05024E-11 | 0 |
| 12 | 0 | 6.17235E-06 | 0 | 0 | 0 |
| 16 | -0.779 | -1.24534E-05 | -2.26222E-06 | 4.31183E-08 | -6.02542E-10 |
| 17 | -99.124 | -1.08635E-05 | -2.08419E-06 | 3.39056E-08 | -4.73623E-10 |
| 21 | 1.929 | -4.12169E-06 | 2.28614E-07 | -1.16894E-10 | 1.20047E-11 |
| 22 | -0.715 | 9.53346E-05 | 5.8739E-07 | -1.69336E-09 | 6.79074E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.2 | mm | 0.0568 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 46.132 | mm | 0.185 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 146.868 | mm | 0.587 | printed | lens table of Example 3 in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 0.745 | mm | 0.00298 | printed | last thickness |
| im_2 | paraxial image distance from the last surface | position 2 | 0.745 | mm | 0.00298 | printed | last thickness |
| im_3 | paraxial image distance from the last surface | position 3 | 0.745 | mm | 0.00298 | printed | last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading of one aspheric block says surface 18. It is read as surface 17, which has the
  asterisk of an aspheric surface in the table. As printed, light on the axis is blurred over 2 mm
  or misses a face; read this way all fields are sharp.
- The space d15 behind the stop is printed for the short end only (5.6292). The other two are worked
  out from the printed total length, which counts the filter plate as air. The same sum gives the
  printed value at the short end.
- The table was read by an AI from the text of the patent and traced before it was taken.

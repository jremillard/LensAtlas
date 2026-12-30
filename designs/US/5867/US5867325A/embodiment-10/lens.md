# Wide-angle zoom lens for a compact camera, 9 elements, 28.24 to 79.1423 mm, f/3.6 to 7

- lens: US5867325A/embodiment-10
- source: US5867325A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.24 to 79.1423
- f_number: 3.6 to 7
- half_field_deg: 37.99 to 15.045
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a compact camera on 35 mm film, with a field of about 75 degrees at the
short end. Groups of negative, positive and negative power. 9 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 28.24 | 3.6 | 37.99 | 17.4357 | 5.8276 | 14.8683 |
| 2 | 44.1529 | 4.62 | 25.745 | 8.573 | 3.5838 | 27.5533 |
| 3 | 79.1423 | 7 | 15.045 | 1.2558 | 2.2306 | 52.2012 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.5972 | 1.3814 | 1.84042 / 43.35 | element 1 |
| 2 | 17.5587 | 3.1782 | air | asphere |
| 3 | 25.4141 | 3.7674 | 1.75520 / 27.53 | element 2 |
| 4 | 278.1139 | d4 | air |  |
| 5 | 17.2463 | 4.7343 | 1.48749 / 70.45 | element 3 |
| 6 | -165.0839 | 1.507 | air |  |
| 7 | infinity | 1.8839 | air | fixed stop |
| 8 | 18.2126 | 5.6512 | 1.56384 / 60.82 | element 4, asphere |
| 9 | -15.9258 | 1.2558 | 1.86074 / 23.01 | element 5 |
| 10 | -84.1314 | 0.8054 | air |  |
| 11 | infinity | 2.097 | air | stop |
| 12 | 50.1432 | 1.507 | 1.69895 / 30.04 | element 6 |
| 13 | -32.2233 | 1.0047 | 1.77279 / 49.45 | element 7 |
| 14 | 20.5654 | d14 | air |  |
| 15 | -191.0295 | 3.1395 | 1.67270 / 32.17 | element 8 |
| 16 | -20.9698 | 2.8256 | air |  |
| 17 | -10.1338 | 1.2558 | 1.74810 / 52.30 | element 9 |
| 18 | -25.1297 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.4851E-05 | -4.133E-08 | -8.8335E-11 | -2.2768E-13 |
| 8 | 0 | -1.3973E-05 | -4.6851E-08 | 5.3572E-10 | -5.2898E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.24 | mm | 0.113 | printed | Table 10 in text.md |
| f_2 | focal length | position 2 | 44.1529 | mm | 0.1766 | printed | Table 10 in text.md |
| f_3 | focal length | position 3 | 79.1423 | mm | 0.3166 | printed | Table 10 in text.md |
| bf_1 | back focal distance | position 1 | 14.8683 | mm | 0.03 | printed | Table 10 in text.md |
| bf_2 | back focal distance | position 2 | 27.5533 | mm | 0.041 | printed | Table 10 in text.md |
| bf_3 | back focal distance | position 3 | 52.2012 | mm | 0.078 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1.6041 for the space behind surface 7 and 2.3766 for the one behind surface 11,
  in tables 10 and 15. With them the focal length would be 27.69 instead of 28.24 mm. Both were
  calculated from the printed focal lengths of the parts (surfaces 5 to 10: 19.8035, surfaces 5 to
  14: 23.4646): 1.8839 and 2.0970. Then all six printed focal lengths and image distances of the
  lens follow to four digits.
- Table 10 prints -1.48510E-9 for A4 of surface 2, table 15 prints -1.48510E-5. The second is right.
  For A8 table 10 prints -8.83350E-11 and table 15 -8.83350E-10. The first is right. The light spot
  over the field shows it.
- Surface 7 is a fixed stop, surface 11 the aperture stop.
- Table 15 of the patent prints the same lens again (embodiment 15 there), focused by moving a part
  of its second group.
- The table was read by an AI from the text of the patent and traced before it was taken.

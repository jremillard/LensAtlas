# Wide-angle lens, 6 elements, 1.87 mm, f/11

- lens: US12135408B2/example-3
- source: US12135408B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.87
- f_number: 11
- half_field_deg: 87.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly". It has
6 elements and 12 aspheric surfaces. The focal length is 1.87 mm at f/11, with a half field of 87.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 87.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -80 | 1.1097 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.7539 | 0.7675 | air | asphere |
| 3 | 1.835 | 0.4762 | 1.62 / 23.5 | element 2, asphere |
| 4 | 1.3938 | 0.7943 | air | asphere |
| 5 | infinity | 0.0781 | air | stop in the patent, stop |
| 6 | 13.9724 | 1.1808 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -2.7711 | 0.4156 | air | 6 in the patent, asphere |
| 8 | 2.2687 | 0.6364 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 4.8886 | 0.4677 | air | 8 in the patent, asphere |
| 10 | -5.4372 | 0.6842 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | -4.8553 | 0.3386 | air | 10 in the patent, asphere |
| 12 | 1.8325 | 1.45 | 1.53 / 55.8 | 11 in the patent, element 6, asphere |
| 13 | 3.1187 | 0.5905 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.7911 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -99.99 | 1.9266E-03 | -1.2032E-05 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.2304 | -3.8757E-04 | -5.5188E-03 | -1.9354E-03 | 3.3592E-03 | -1.3545E-03 | 2.7579E-04 | -2.2796E-05 |
| 3 | -1.2226 | 2.1661E-02 | -1.9365E-02 | 2.9018E-03 | 0 | 0 | 0 | 0 |
| 4 | -0.0924 | 8.1592E-02 | -1.3541E-01 | 6.8303E-01 | -1.7186E+00 | 2.5184E+00 | -2.0078E+00 | 6.9115E-01 |
| 6 | -98.4665 | 3.3871E-02 | -3.8519E-01 | 2.0322E+00 | -5.9396E+00 | 9.8211E+00 | -8.5758E+00 | 3.0717E+00 |
| 7 | 0 | -9.7708E-02 | 9.707E-02 | -9.3418E-02 | 5.6717E-02 | -1.3693E-02 | -2.1874E-03 | 1.3395E-03 |
| 8 | -9.3447 | -1.6312E-02 | 3.4585E-03 | 5.6847E-05 | -1.1692E-03 | 9.647E-04 | -2.7375E-04 | 2.5609E-05 |
| 9 | -31.2996 | 2.2347E-02 | -5.6048E-02 | 4.4133E-02 | -2.1924E-02 | 6.9003E-03 | -1.1826E-03 | 8.2298E-05 |
| 10 | -56.1254 | 5.5178E-02 | -7.0779E-02 | 4.0918E-02 | -1.412E-02 | 3.1226E-03 | -4.2228E-04 | 2.5887E-05 |
| 11 | 0 | -1.9066E-02 | 1.3607E-02 | -1.0054E-02 | 6.5827E-03 | -2.0971E-03 | 3.116E-04 | -1.7661E-05 |
| 12 | -5.3292 | -9.5164E-03 | -4.9435E-03 | 3.2227E-03 | -8.1158E-04 | 1.0696E-04 | -7.1475E-06 | 1.9116E-07 |
| 13 | -0.094 | -4.6205E-02 | 8.483E-03 | -1.3074E-03 | 1.065E-04 | -3.6526E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.87 | mm | 0.00748 | printed | lens table of Example 3 in text.md |
| f_element5 | focal length of element 5 in air |  | 61.14 | mm | 0.489 | printed | lens table of Example 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.24 | mm | 0.0259 | printed | lens table of Example 3 in text.md |
| f_element6 | focal length of element 6 in air |  | 6.06 | mm | 0.0485 | printed | lens table of Example 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -15.92 | mm | 0.127 | printed | lens table of Example 3 in text.md |
| f_element3 | focal length of element 3 in air |  | 4.49 | mm | 0.0359 | printed | lens table of Example 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 7.4 | mm | 0.0592 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.85249). The
  patent means something else, or the number was misread.
- The F-number is the one the patent names for the invention as a whole, not next to the table.

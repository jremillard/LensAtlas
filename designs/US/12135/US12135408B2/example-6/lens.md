# Wide-angle lens, 6 elements, 1.87 mm, f/11

- lens: US12135408B2/example-6
- source: US12135408B2
- example: Example 6, in text.md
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
| 1 | 47.3234 | 1.1734 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.581 | 0.9888 | air | asphere |
| 3 | 2.0233 | 0.4737 | 1.62 / 23.5 | element 2, asphere |
| 4 | 1.6177 | 0.6029 | air | asphere |
| 5 | infinity | 0.0617 | air | stop in the patent, stop |
| 6 | 1114.586 | 1.0743 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -2.3427 | 0.4482 | air | 6 in the patent, asphere |
| 8 | 2.2302 | 0.6251 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 2.7575 | 0.2973 | air | 8 in the patent, asphere |
| 10 | 38.5043 | 0.9457 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | -4.7855 | 0.3561 | air | 10 in the patent, asphere |
| 12 | 2.0204 | 1.3708 | 1.53 / 55.8 | 11 in the patent, element 6, asphere |
| 13 | 2.8214 | 0.5905 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.7725 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 68.1805 | 1.2403E-03 | -8.7272E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.0496 | 1.5361E-02 | -7.2896E-03 | 1.874E-03 | -1.8662E-03 | 1.0462E-03 | -2.3724E-04 | 1.8997E-05 |
| 3 | -1.7784 | 3.0624E-02 | -3.4178E-02 | 7.1144E-03 | 0 | 0 | 0 | 0 |
| 4 | -0.1242 | 8.1784E-02 | -1.6804E-01 | 7.932E-01 | -2.2051E+00 | 3.6935E+00 | -3.2906E+00 | 1.2423E+00 |
| 6 | -99.99 | 3.3945E-02 | -6.8086E-01 | 4.4276E+00 | -1.6169E+01 | 3.3357E+01 | -3.633E+01 | 1.6229E+01 |
| 7 | 0 | -9.3465E-02 | 1.1142E-01 | -1.386E-01 | 1.1636E-01 | -5.311E-02 | 8.9465E-03 | 6.867E-04 |
| 8 | -11.4277 | -1.3441E-02 | -7.3627E-04 | -6.3023E-04 | 1.5496E-03 | -4.5745E-04 | 3.5111E-05 | 7.631E-07 |
| 9 | -12.6958 | 6.31E-03 | -2.8234E-02 | 2.2757E-02 | -1.2361E-02 | 4.0744E-03 | -6.9475E-04 | 4.6929E-05 |
| 10 | 82.6308 | 3.3704E-02 | -4.0311E-02 | 3.0519E-02 | -1.4777E-02 | 4.2258E-03 | -6.62E-04 | 4.3489E-05 |
| 11 | 0 | -4.1325E-02 | 3.3237E-02 | -1.5755E-02 | 6.4782E-03 | -1.6616E-03 | 2.1624E-04 | -1.0902E-05 |
| 12 | -5.8055 | -1.581E-02 | 4.3852E-04 | 6.7938E-04 | -1.9894E-04 | 2.9923E-05 | -2.2609E-06 | 6.7124E-08 |
| 13 | -0.2747 | -5.2796E-02 | 8.6321E-03 | -1.2122E-03 | 9.754E-05 | -3.3834E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.87 | mm | 0.00748 | printed | lens table of Example 6 in text.md |
| f_element5 | focal length of element 5 in air |  | 8.13 | mm | 0.065 | printed | lens table of Example 6 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.13 | mm | 0.025 | printed | lens table of Example 6 in text.md |
| f_element6 | focal length of element 6 in air |  | 8.47 | mm | 0.0678 | printed | lens table of Example 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -23.52 | mm | 0.188 | printed | lens table of Example 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 4.43 | mm | 0.0354 | printed | lens table of Example 6 in text.md |
| f_element4 | focal length of element 4 in air |  | 15.68 | mm | 0.125 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.85191). The
  patent means something else, or the number was misread.
- The F-number is the one the patent names for the invention as a whole, not next to the table.

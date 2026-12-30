# Camera lens, 6 elements, 1.35 mm, f/2.0

- lens: US8902516B2/example-9
- source: US8902516B2
- example: Example 9, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.35
- f_number: 2.0
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 1.35 mm at f/2.0.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table. The text says that the full field of all examples is about 187
  to 213 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.902 | 1.1 | 1.8348 / 42.7 | element 1 |
| 2 | 4.4051 | 2.28419 | air |  |
| 3 | -12.6079 | 1.04 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 1.9862 | 1.16 | air | asphere |
| 5 | 3.0722 | 2.7 | 1.5836 / 30.3 | element 3, asphere |
| 6 | 11.8857 | 0.37412 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 6.5423 | 2.65028 | 1.755 / 52.3 | element 4 |
| 9 | -3.0399 | 0.2 | air |  |
| 10 | -3.7244 | 0.8 | 1.9229 / 18.9 | element 5 |
| 11 | infinity | 0.15 | air |  |
| 12 | 6.0446 | 2.18621 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -2.2636 | 0.15 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.4612 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.0 | 4.0069111E-02 | -1.0909752E-03 | -1.3279741E-03 | -2.9995516E-04 | -3.4295467E-05 | 2.5779545E-06 | 2.7220272E-06 |
| 4 | -1.0 | 8.2560885E-02 | -3.0360645E-02 | 2.2741841E-02 | 9.6717044E-03 | 2.4785786E-04 | -1.2229525E-03 | -7.2553014E-04 |
| 5 | -1.0 | 8.745659E-04 | 2.0155204E-02 | 2.32533E-03 | 1.9642746E-03 | 5.7665814E-04 | -3.116091E-04 | -2.569358E-04 |
| 6 | -1.0 | -1.0692445E-03 | 2.0303446E-02 | 8.5300591E-03 | -1.5532655E-02 | 1.5380491E-02 | 1.9831757E-02 | -2.8620761E-03 |
| 12 | -1.0 | 3.7095217E-03 | -8.0479542E-03 | 4.0113299E-04 | 4.8901267E-04 | 1.2037604E-04 | 1.6800157E-05 | 8.7837836E-07 |
| 13 | -1.0 | -3.1701632E-03 | 1.4949781E-02 | -1.6526096E-03 | -7.6448035E-04 | 7.7806763E-06 | 9.0411191E-05 | 3.3260105E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 9.6435612E-07 | 2.2888744E-07 | 3.2384867E-08 | -4.0320178E-09 | -4.0453984E-09 | -1.5185435E-09 | -3.3545315E-10 |
| 4 | -2.8896308E-04 | -8.1722105E-05 | -9.5466925E-06 | 7.281951E-06 | 6.389082E-06 | 3.5068963E-06 | 1.2056015E-06 |
| 5 | -3.6940471E-05 | 4.474164E-05 | 2.9790932E-05 | 7.5334511E-06 | -2.0806878E-06 | -3.2571365E-06 | -1.8064487E-06 |
| 6 | -2.0873767E-02 | -1.692473E-02 | 1.482703E-02 | -1.6216016E-02 | 8.4843674E-02 | -7.3921216E-02 | -3.4462017E-02 |
| 12 | -4.1257802E-07 | -3.648759E-07 | -2.3990376E-07 | -1.633899E-07 | -6.9089596E-08 | -1.5089532E-08 | 4.9984567E-09 |
| 13 | 6.2991049E-06 | -1.3334462E-06 | -1.2835506E-06 | -4.3091334E-07 | -1.1541086E-08 | 8.5485572E-08 | 6.5289266E-08 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -1.9409567E-11 | 3.5294468E-11 | 6.9043377E-12 | -1.1648345E-12 |
| 4 | 1.5040624E-07 | -1.3207801E-07 | -1.0394735E-07 | 9.4001663E-09 |
| 5 | -3.7060931E-07 | 1.9736093E-07 | 2.3130887E-07 | -4.9879361E-08 |
| 6 | 1.2026944E-01 | -1.1095025E-01 | 4.0575315E-02 | -2.5535099E-03 |
| 12 | 8.3139381E-09 | 3.9165007E-09 | -4.8590675E-10 | -5.8108764E-10 |
| 13 | -2.3251194E-08 | 9.4758948E-09 | -6.0155654E-09 | 8.249449E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.35 | mm | 0.006 | printed | lens table of Example 9 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.27 | mm | 0.0582 | printed | lens table of Example 9 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.11 | mm | 0.0249 | printed | lens table of Example 9 in text.md |
| f_element5 | focal length of element 5 in air |  | -4.04 | mm | 0.0323 | printed | lens table of Example 9 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.8 | mm | 0.051 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A16 of surface 13 is 6.5289266E-08, the patent text has 6.5289266E-06. The
  sister examples have this power of ten, and the picture away from the axis is sharper with it.
- The F-number 2.0 is the one the text gives for all examples.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -3.13608). The patent means something else, or the number was misread.

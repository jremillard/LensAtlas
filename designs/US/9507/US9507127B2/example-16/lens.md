# Camera lens, 7 elements, 4.88 mm

- lens: US9507127B2/example-16
- source: US9507127B2
- example: Example 16, TABLE-US-00016 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.88
- f_number: 1.5
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 4.88 mm.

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
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.003 | 0.9 | 1.5891 / 61.1 | element 1 |
| 2 | 3.9455 | 2.8 | air |  |
| 3 | -11.8641 | 3.5 | 1.9037 / 31.3 | element 2 |
| 4 | -6.5817 | 0.3 | air |  |
| 5 | 16.9575 | 2.7 | 1.5316 / 55.5 | element 3, asphere |
| 6 | -10.476 | 0.2 | air | asphere |
| 7 | infinity | 0.7 | air | stop |
| 8 | -6.1023 | 0.8 | 1.6335 / 23.6 | element 4, asphere |
| 9 | 9.3048 | 0.6 | air | asphere |
| 10 | 9.3932 | 2.8 | 1.5316 / 55.5 | element 5, asphere |
| 11 | -8.0869 | 0.1072 | air | asphere |
| 12 | 8.3763 | 3.75 | 1.5891 / 61.1 | element 6 |
| 13 | -10.8731 | 0.88 | air |  |
| 14 | -10.762 | 0.8502 | 1.6335 / 23.6 | element 7, asphere |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.64752 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | -2.1138382 | -3.476993E-03 | -1.4223212E-04 | -1.058136E-05 | -8.1360916E-08 | -1.4896773E-12 | 6.4283816E-10 | 5.7828276E-10 |
| 6 | 7.7954059 | -1.5265484E-03 | -2.0468882E-04 | 7.3822399E-06 | 3.7821209E-07 | 9.2017008E-08 | 9.4621626E-09 | -1.8408636E-09 |
| 8 | -14.920021 | 4.2721162E-03 | -2.7483897E-04 | 2.0464966E-06 | 1.2031986E-06 | 5.9632645E-08 | -2.6120073E-08 | -6.9128631E-10 |
| 9 | -1 | 1.2173078E-03 | 5.0751214E-04 | -1.1298208E-05 | -1.0993132E-07 | -5.3080984E-08 | -7.895602E-09 | 1.4928516E-09 |
| 10 | 0 | -8.7145767E-03 | 9.5934935E-04 | -2.9885231E-05 | 1.2852898E-06 | -2.0799345E-08 | 1.5627358E-09 | -4.0966708E-11 |
| 11 | -14.477239 | -3.6226975E-03 | 1.5953523E-04 | -3.5700242E-06 | 4.4833332E-08 | 9.1264588E-10 | -7.9172033E-10 | -1.7983636E-11 |
| 14 | 10.103399 | 7.3743944E-04 | -1.2354179E-06 | 6.8254553E-06 | -1.981187E-07 | 8.7061914E-08 | 1.587096E-08 | -3.236649E-09 |

| surface | A10 | A11 |
|---|---|---|
| 5 | -3.9650081E-11 | -1.2631232E-12 |
| 6 | -5.9800502E-11 | 1.0248657E-11 |
| 8 | 5.5257486E-10 | -3.7507223E-11 |
| 9 | -6.2921663E-11 | -3.5989278E-12 |
| 10 | 5.5290144E-11 | -7.0592798E-12 |
| 11 | -1.086393E-11 | 1.8617632E-12 |
| 14 | -2.4725942E-11 | 2.1052658E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

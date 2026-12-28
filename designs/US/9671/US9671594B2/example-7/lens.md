# Camera lens, 9 elements, 35.566 mm, f/2.09

- lens: US9671594B2/example-7
- source: US9671594B2
- example: Example 7, TABLE-US-00013 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.566
- f_number: 2.09
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 35.566 mm at f/2.09, with a half field of 24.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.86396 | 2.75 | 1.883 / 40.76 | element 1 |
| 2 | 187.87528 | 0.1 | air |  |
| 3 | 26.59632 | 4.14 | 1.755 / 52.32 | element 2 |
| 4 | -612.95 | 1.05 | 1.89286 / 20.36 | element 3 |
| 5 | 89.40276 | 3.08 | air |  |
| 6 | -247.49764 | 0.81 | 1.741 / 52.64 | element 4 |
| 7 | 19.65838 | 7.39 | air |  |
| 8 | infinity | 4.43 | air | stop |
| 9 | 70.78115 | 3.12 | 1.61644 / 63.68 | element 5, asphere |
| 10 | -25.83658 | 0.23 | air | asphere |
| 11 | -24.13413 | 4.39 | 1.7725 / 49.6 | element 6 |
| 12 | -10.712 | 0.86 | 1.60342 / 38.03 | element 7 |
| 13 | 22.472 | 7.48 | 1.7725 / 49.6 | element 8 |
| 14 | -22.472 | 5.5 | air |  |
| 15 | -14.20456 | 1.26 | 1.51565 / 63.12 | element 9, asphere |
| 16 | -76.47328 | 8.654 | air | asphere |
| 17 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 18 | infinity | 1.788 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | -1.04748686 | -1.2643757E-18 | 1.021692E-05 | 2.186478E-05 | -6.9433166E-05 | 4.7723505E-05 | -1.4696368E-05 | 9.4009715E-07 |
| 10 | -0.54007933 | -1.2747005E-17 | 1.4016931E-05 | 1.5103804E-04 | -2.2790821E-04 | 1.4011375E-04 | -3.8235968E-05 | 1.0173002E-06 |
| 15 | -2.6703883 | 5.8480884E-18 | 1.0770917E-05 | 1.4649414E-04 | -8.2786006E-05 | 1.2310906E-05 | 1.6308258E-06 | -6.3890595E-07 |
| 16 | 9.635854 | 1.7056924E-18 | 3.0808419E-04 | -2.7002421E-05 | -3.4907325E-05 | 1.1179913E-05 | -5.6151194E-07 | -2.5345123E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 9 | 7.7870159E-07 | -2.3390811E-07 | 1.0087428E-08 | 6.7459401E-09 | -1.218427E-09 | -8.2238889E-12 | 2.2465541E-11 |
| 10 | 1.8791236E-06 | -3.176437E-07 | -3.0545741E-08 | 1.1424148E-08 | -5.0369035E-11 | -2.0406393E-10 | 9.1999895E-12 |
| 15 | 2.5697721E-08 | 1.0562097E-08 | -1.2976636E-09 | -3.1107963E-11 | 1.6643896E-11 | -1.0362919E-12 | -6.4890221E-14 |
| 16 | 3.5310434E-08 | 2.0771155E-09 | -6.8236066E-10 | 1.8178443E-11 | 5.7618289E-12 | -4.7002951E-13 | -1.40415E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 9 | -1.902732E-12 | -7.6964398E-14 | 1.848246E-14 | -7.4588583E-16 |
| 10 | 1.951188E-12 | -1.3393169E-13 | -7.9478221E-15 | 6.6921794E-16 |
| 15 | 1.1725064E-14 | -2.3337995E-16 | -3.7550897E-17 | 1.7303248E-18 |
| 16 | 3.0623247E-15 | -6.0945939E-17 | -6.5919127E-18 | 2.7060223E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.566 | mm | 0.142 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

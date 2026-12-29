# Camera lens, 7 elements, 4.85 mm

- lens: US9507127B2/example-13
- source: US9507127B2
- example: Example 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.85
- f_number: 1.5
- half_field_deg: 34.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 4.85 mm.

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
- Half field: 34.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.0767 | 0.9 | 1.58913 / 61.1 | element 1 |
| 2 | 3.8767 | 2.8 | air |  |
| 3 | -14.9165 | 3.5 | 1.90366 / 31.3 | element 2 |
| 4 | -7.9821 | 0.3 | air |  |
| 5 | 8.9319 | 2.4719 | 1.53158 / 55.5 | element 3, asphere |
| 6 | -19.4733 | 0.2 | air | asphere |
| 7 | infinity | 0.7121 | air | stop |
| 8 | -5.6092 | 0.8 | 1.6335 / 23.6 | element 4, asphere |
| 9 | 10.7264 | 0.6 | air | asphere |
| 10 | 14.1265 | 2.8 | 1.53158 / 55.5 | element 5, asphere |
| 11 | -7.6775 | 0.1072 | air | asphere |
| 12 | 6.2949 | 3.75 | 1.58913 / 61.1 | element 6 |
| 13 | -10.719 | 0.8799 | air |  |
| 14 | -9.3658 | 0.8503 | 1.6335 / 23.6 | element 7, asphere |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.6497 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | -1.6575034 | -8.9495999E-04 | -8.2737678E-05 | -6.5386728E-06 | -1.8140859E-07 | 1.0412275E-08 | 2.0288337E-09 | 6.3022772E-10 |
| 6 | 32.927014 | 2.1528879E-03 | -6.0881532E-04 | 1.9726718E-05 | 3.3610736E-07 | 9.4026874E-08 | 1.0770156E-08 | -1.5882368E-09 |
| 8 | -13.589367 | 4.1122567E-03 | -4.1957196E-04 | 3.6683667E-06 | 1.3058744E-06 | 8.2926735E-08 | -2.4691888E-08 | -1.0241661E-09 |
| 9 | -1 | -9.285268E-04 | 5.910642E-04 | -1.3505197E-05 | -1.6490412E-08 | -6.5279093E-08 | -7.9294268E-09 | 1.4589556E-09 |
| 10 | 0 | -1.1118621E-02 | 1.1534105E-03 | -5.3518559E-05 | 1.9124729E-06 | -3.267044E-08 | -3.9115857E-11 | -1.3707878E-10 |
| 11 | 1.2998481 | -8.5075838E-04 | -2.4305063E-05 | 6.8191949E-06 | -3.9498819E-07 | -2.2528855E-09 | -8.9173614E-10 | -5.5444904E-11 |
| 14 | 6.0406344 | -7.6940529E-04 | 5.895943E-05 | -1.6600756E-07 | -1.8870815E-07 | 7.6746246E-08 | 1.5664395E-08 | -3.2512148E-09 |

| surface | A10 | A11 |
|---|---|---|
| 5 | -7.1532671E-11 | 8.3743476E-13 |
| 6 | -3.9092328E-11 | 4.8933968E-12 |
| 8 | 6.0802052E-10 | -4.6108927E-11 |
| 9 | 1.1576128E-10 | -1.6068907E-11 |
| 10 | 1.5049943E-10 | -8.9208625E-13 |
| 11 | -4.1476137E-12 | 1.2251155E-12 |
| 14 | -2.0391678E-11 | 1.8844967E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.85 | mm | 0.0194 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

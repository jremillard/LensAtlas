# Camera lens, 7 elements, 4.83 mm

- lens: US9507127B2/example-14
- source: US9507127B2
- example: Example 14, TABLE-US-00014 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.83
- f_number: 1.5
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 4.83 mm.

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
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.682 | 0.9 | 1.5891 / 61.1 | element 1 |
| 2 | 3.9538 | 2.8 | air |  |
| 3 | -13.7354 | 3.5 | 1.9037 / 31.3 | element 2 |
| 4 | -7.7227 | 0.3 | air |  |
| 5 | 9.3 | 2.3656 | 1.5316 / 55.5 | element 3, asphere |
| 6 | -16.0593 | 0.2 | air | asphere |
| 7 | infinity | 0.7 | air | stop |
| 8 | -6.7169 | 0.8 | 1.6335 / 23.6 | element 4, asphere |
| 9 | 9.0604 | 0.6 | air | asphere |
| 10 | 13.456 | 2.8 | 1.5316 / 55.5 | element 5, asphere |
| 11 | -8.3193 | 0.1072 | air | asphere |
| 12 | 6.4814 | 3.75 | 1.5891 / 61.1 | element 6 |
| 13 | -10.8936 | 0.88 | air |  |
| 14 | -9.2938 | 0.8502 | 1.6335 / 23.6 | element 7, asphere |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.58794 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | -1.22328258 | -1.1777139E-03 | -5.8035674E-05 | -8.3419155E-06 | -1.4191306E-07 | 4.6906167E-09 | 1.7609689E-09 | 6.6249877E-10 |
| 6 | 17.570847 | 2.5769746E-03 | -4.5458818E-04 | 5.3581057E-06 | 3.5571305E-07 | 9.3070408E-08 | 1.082421E-08 | -1.5700239E-09 |
| 8 | -16.874785 | 5.2018291E-03 | -3.6889772E-04 | -2.9720629E-06 | 1.461683E-06 | 9.3806375E-08 | -2.4603117E-08 | -1.122949E-09 |
| 9 | -1 | -1.3193175E-04 | 6.1057877E-04 | -7.1968467E-06 | 1.39676E-07 | -4.377753E-08 | -7.3856269E-09 | 1.5278744E-09 |
| 10 | 0 | -8.3634504E-03 | 9.4907494E-04 | -2.4501313E-05 | 9.6814795E-07 | -2.5559814E-08 | 6.67821E-10 | 2.7324032E-11 |
| 11 | -14.045935 | -3.8039804E-03 | 1.5372661E-04 | -6.6093719E-06 | -1.3881925E-08 | -3.7096749E-09 | -1.0553584E-09 | -5.9068872E-11 |
| 14 | 5.712809 | -9.0642752E-04 | -1.2290007E-05 | 4.4523987E-06 | -2.8630636E-07 | 7.3852015E-08 | 1.502862E-08 | -3.3080073E-09 |

| surface | A10 | A11 |
|---|---|---|
| 5 | -6.3471392E-11 | 9.7534675E-13 |
| 6 | -3.2497655E-11 | 5.1772793E-12 |
| 8 | 5.6732402E-10 | -4.0217034E-11 |
| 9 | 1.5836154E-10 | -3.2571115E-11 |
| 10 | 1.015509E-10 | -1.7384098E-12 |
| 11 | -3.0957111E-12 | 1.3333855E-12 |
| 14 | -9.9541232E-12 | 1.8902135E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.83 | mm | 0.0193 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

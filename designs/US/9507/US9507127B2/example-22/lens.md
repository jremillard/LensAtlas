# Camera lens, 7 elements, 4.85 mm

- lens: US9507127B2/example-22
- source: US9507127B2
- example: Example 22, TABLE-US-00022 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.85
- f_number: 1.5
- half_field_deg: 34.8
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
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.0056 | 0.9 | 1.5891 / 61.1 | element 1 |
| 2 | 3.8724 | 2.8 | air |  |
| 3 | -32.4747 | 3.4999 | 1.9037 / 31.3 | element 2 |
| 4 | -13.0377 | 0.3 | air |  |
| 5 | 15.2776 | 2.0022 | 1.5316 / 55.5 | element 3, asphere |
| 6 | -11.8624 | 0.2 | air | asphere |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -6.2056 | 1 | 1.6335 / 23.6 | element 4, asphere |
| 9 | -243.0813 | 0.6 | air | asphere |
| 10 | -89.4026 | 2.9956 | 1.5316 / 55.5 | element 5, asphere |
| 11 | -6.9442 | 0.1072 | air | asphere |
| 12 | 6.3243 | 4.1895 | 1.618 / 63.3 | element 6 |
| 13 | -8.5495 | 0.88 | air |  |
| 14 | -5.1841 | 0.8502 | 1.6335 / 23.6 | element 7, asphere |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.90998 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | -0.21183375 | -4.874231E-04 | 1.2069361E-05 | -3.8428797E-06 | -5.5627137E-08 | 2.4689284E-09 | 1.434999E-09 | 6.9510273E-10 |
| 6 | -0.37815412 | -1.5996449E-04 | -8.6173667E-05 | -3.1984517E-06 | 3.9299487E-07 | 8.869687E-08 | 8.3338978E-09 | -1.649726E-09 |
| 8 | -1.0074919459 | 5.5610017E-03 | -3.6020997E-04 | 6.5700553E-06 | 1.3203187E-06 | 8.8854337E-08 | -2.3114873E-08 | -1.161116E-09 |
| 9 | -1 | 6.6659897E-03 | 1.935697E-04 | 5.3557531E-06 | 3.2220795E-07 | -2.5236817E-08 | -8.8925179E-09 | 1.9563284E-10 |
| 10 | 0 | 1.4181041E-03 | 3.5673677E-04 | -1.4143995E-05 | -2.4534805E-07 | -2.3729582E-08 | 1.0148868E-09 | -3.8662082E-11 |
| 11 | -1.17512133 | -7.4840516E-04 | -4.4572226E-05 | -6.8050491E-07 | -6.0544058E-08 | -2.8155309E-09 | -9.9772403E-10 | -4.5553936E-11 |
| 14 | -3.2419138 | -4.5725144E-03 | 2.996678E-05 | -1.9093698E-06 | -3.2685054E-07 | 6.6575677E-08 | 2.0113809E-08 | -3.072622E-09 |

| surface | A10 | A11 |
|---|---|---|
| 5 | -5.0970771E-11 | -5.1632835E-13 |
| 6 | -7.3667181E-11 | 9.6115209E-12 |
| 8 | 4.7095185E-10 | -4.2274144E-11 |
| 9 | -3.2854881E-11 | -8.2871324E-12 |
| 10 | 7.7485228E-11 | -2.6923963E-12 |
| 11 | -1.510075E-12 | 1.3733586E-12 |
| 14 | 7.6250629E-11 | 4.6548611E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.85 | mm | 0.0194 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

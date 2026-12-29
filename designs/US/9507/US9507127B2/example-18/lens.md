# Camera lens, 7 elements, 4.88 mm

- lens: US9507127B2/example-18
- source: US9507127B2
- example: Example 18, TABLE-US-00018 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.88
- f_number: 1.5
- half_field_deg: 34.7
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
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.0101 | 0.9 | 1.5891 / 61.1 | element 1 |
| 2 | 3.8928 | 2.8 | air |  |
| 3 | -32.6406 | 3.5 | 1.9037 / 31.3 | element 2 |
| 4 | -12.001 | 0.3 | air |  |
| 5 | 13.5021 | 2 | 1.5316 / 55.5 | element 3, asphere |
| 6 | -19.5434 | 0.2 | air | asphere |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -7.3027 | 1 | 1.6335 / 23.6 | element 4, asphere |
| 9 | 932.6397 | 0.6 | air | asphere |
| 10 | -88.0895 | 2.8 | 1.5316 / 55.5 | element 5, asphere |
| 11 | -6.926 | 0.1072 | air | asphere |
| 12 | 5.7834 | 3.8224 | 1.5891 / 61.1 | element 6 |
| 13 | -8.4157 | 0.88 | air |  |
| 14 | -4.9164 | 0.8503 | 1.6335 / 23.6 | element 7, asphere |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.78448 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0.0000191 | -5.3929568E-04 | -4.8003271E-06 | -2.312933E-06 | -3.1395129E-08 | 3.0143802E-09 | 1.3747862E-09 | 6.9637809E-10 |
| 6 | 0.2314022 | -5.1599618E-04 | -1.4241048E-04 | 1.4964013E-06 | 4.5038888E-07 | 9.5286771E-08 | 8.9328604E-09 | -1.647033E-09 |
| 8 | -0.89575344 | 3.8092916E-03 | -3.0717207E-04 | 1.0097921E-05 | 1.386246E-06 | 9.6808818E-08 | -2.2174664E-08 | -1.0545713E-09 |
| 9 | -1 | 5.1974965E-03 | 2.5896987E-04 | 1.7040731E-06 | 3.0740978E-07 | -2.6007116E-08 | -8.9270693E-09 | 2.2729822E-10 |
| 10 | 0 | 1.638869E-03 | 3.7618132E-04 | -1.9271569E-05 | -6.0763124E-07 | -2.5104605E-08 | 9.30047E-10 | -4.392813E-11 |
| 11 | -1.20213197 | -6.7130128E-04 | -1.4394891E-05 | -4.1454595E-06 | -3.9507558E-08 | -2.6740996E-09 | -9.805846E-10 | -4.6056212E-11 |
| 14 | -3.9781838 | -5.7381676E-03 | 6.0351652E-05 | -7.0558944E-07 | -4.0513488E-07 | 5.9318259E-08 | 2.0517587E-08 | -2.7109014E-09 |

| surface | A10 | A11 |
|---|---|---|
| 5 | -5.0255229E-11 | -2.6726581E-13 |
| 6 | -7.200517E-11 | 9.8925896E-12 |
| 8 | 4.7715814E-10 | -4.2828236E-11 |
| 9 | -1.7260353E-11 | -8.222886E-12 |
| 10 | 7.6645482E-11 | -2.4700539E-12 |
| 11 | -1.7198932E-12 | 1.3199752E-12 |
| 14 | 6.5287256E-11 | 4.3013196E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

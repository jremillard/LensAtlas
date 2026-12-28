# Camera lens, 10 elements, 15.46 mm, f/2.88

- lens: US9465202B2/example-3
- source: US9465202B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.46
- f_number: 2.88
- half_field_deg: 42.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus". It
has 10 elements and 4 aspheric surfaces. The focal length is 15.46 mm at f/2.88, with a half field
of 42.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.368 | 1.28 | 1.62041 / 60.3 | element 1 |
| 2 | 14.272 | 2.33 | air |  |
| 3 | 9.467 | 2.5 | 1.6968 / 55.5 | element 2, asphere |
| 4 | 6.253 | 7.99 | air | asphere |
| 5 | 19.224 | 10.32 | 1.83481 / 42.7 | element 3 |
| 6 | -24.614 | 4 | 1.84666 / 23.8 | element 4 |
| 7 | -49.334 | 3.5 | air |  |
| 8 | infinity | 4 | air | stop |
| 9 | -14.173 | 0.8 | 1.51742 / 52.4 | element 5 |
| 10 | 14.108 | 2.95 | 1.497 / 81.5 | element 6 |
| 11 | -579.192 | 0.15 | air |  |
| 12 | 26.417 | 5.15 | 1.59522 / 67.7 | element 7 |
| 13 | -14.112 | 0.16 | air |  |
| 14 | -75.656 | 2.7 | 1.58312 / 59.4 | element 8, asphere |
| 15 | -15.853 | 0.15 | air | asphere |
| 16 | -14.184 | 1.05 | 1.673 / 38.1 | element 9 |
| 17 | 61.544 | 4.54 | 1.497 / 81.5 | element 10 |
| 18 | -21.894 | 15.6 | air |  |
| 19 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.014599 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.3208661E-04 | 4.052437E-05 | -1.4850516E-05 | 6.1217287E-07 | 1.2975616E-08 | -1.1303789E-09 | -6.5526765E-11 |
| 4 | -1 | 6.5424628E-04 | -1.3653009E-05 | -7.1675113E-06 | -7.0296219E-07 | 2.844401E-08 | 2.3450021E-09 | -2.9623894E-11 |
| 14 | -1 | 1.0529056E-03 | -5.2257638E-04 | -3.4473682E-04 | 5.0279297E-04 | -2.4284857E-04 | 3.8449764E-05 | 9.592936E-06 |
| 15 | -1 | 2.0038988E-03 | -2.4316313E-03 | 1.3262039E-03 | -2.6396988E-04 | -5.0891205E-05 | 2.8162254E-05 | -8.5213671E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -2.5470778E-13 | 1.4919223E-13 | 9.7671945E-15 | 2.2050248E-16 | -1.4298172E-17 | -2.0056774E-18 | -1.3015281E-19 |
| 4 | -1.1374226E-11 | -7.6921193E-13 | -2.0771859E-14 | 8.1358888E-16 | 1.7301302E-16 | 1.4373148E-17 | 9.1125714E-19 |
| 14 | -4.7788576E-06 | 4.4094477E-07 | 1.0955305E-07 | -2.6889425E-08 | 5.1555347E-10 | 4.1805574E-10 | -4.3160688E-11 |
| 15 | -1.1793944E-06 | 1.0704065E-07 | 3.2734998E-08 | -4.4312739E-09 | -5.5463237E-10 | 1.0524477E-10 | 4.0137518E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -4.8979331E-21 | 4.1230613E-23 | 2.7123602E-23 | 3.1611918E-24 |
| 4 | 4.6402524E-20 | 1.8143374E-21 | 3.5704141E-23 | -2.3804147E-24 |
| 14 | -6.5726414E-13 | 3.3491673E-13 | -1.8401484E-14 | 2.8240955E-16 |
| 15 | -1.3923535E-12 | 2.3442918E-14 | 7.1987538E-15 | -3.4821501E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.46 | mm | 0.0618 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 17.45 | mm | 0.0698 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.95 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

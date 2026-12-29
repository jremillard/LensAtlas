# Camera lens, 5 elements, 4.63 mm

- lens: US9753248B2/example-7
- source: US9753248B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: 1.9
- half_field_deg: 27.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 4 aspheric surfaces. The focal length is 4.63 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.001 | 1 | 1.755 / 52.3 | element 1 |
| 2 | 3.0793 | 2.1 | air |  |
| 3 | 7.0079 | 3.82 | 1.83481 / 42.7 | element 2 |
| 4 | -6.4679 | -0.1 | air |  |
| 5 | infinity | 1.9999 | air | stop |
| 6 | -2.5212 | 0.75 | 1.63355 / 23.6 | element 3, asphere |
| 7 | 5.6785 | 0.1833 | air | asphere |
| 8 | 4.2116 | 1.756 | 1.53159 / 55.4 | element 4, asphere |
| 9 | -6.3035 | 0.2285 | air | conic |
| 10 | 3.5504 | 1.7801 | 1.53159 / 55.4 | element 5, asphere |
| 11 | infinity | 4.5 | air |  |
| 12 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.0752 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | -7.0064335E-03 | 1.1086219E-02 | 6.4929591E-04 | -1.0343992E-03 | -2.5257028E-04 | 1.1206013E-04 | 5.7778619E-05 |
| 7 | -1 | -1.7780435E-02 | -9.0156893E-04 | 2.2051457E-03 | -1.783632E-04 | 7.5186035E-05 | -1.5953957E-04 | 7.7273291E-05 |
| 8 | -4.1504 | -1.1035257E-02 | 4.9965325E-03 | -3.5864144E-04 | -1.8951648E-04 | -8.7447815E-05 | 1.5592921E-05 | 4.8136569E-05 |
| 9 | 0.2275186 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | -9.0705078E-04 | -7.6494641E-03 | 1.1086861E-03 | 3.328357E-04 | -1.2479688E-04 | 9.961112E-06 | 0 |

| surface | A10 |
|---|---|
| 6 | -3.2184804E-05 |
| 7 | -1.4400348E-05 |
| 8 | -1.4509871E-05 |
| 9 | 0 |
| 10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

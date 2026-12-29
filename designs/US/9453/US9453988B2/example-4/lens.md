# Camera lens, 6 elements, 4.8 mm

- lens: US9453988B2/example-4
- source: US9453988B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.8
- f_number: 1.6
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 5 aspheric surfaces. The focal length is 4.8 mm.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.9973 | 0.9 | 1.755 / 52.3 | element 1 |
| 2 | 3.7393 | 2.79978 | air |  |
| 3 | 8.3494 | 3.80004 | 1.83481 / 42.7 | element 2 |
| 4 | -7.7315 | 0.2 | air |  |
| 5 | infinity | 0.80018 | air | stop |
| 6 | -4.7516 | 1.27018 | 1.642 / 22 | element 3, asphere |
| 7 | 166.8241 | 2 | 1.53391 / 55.9 | element 4, asphere |
| 8 | -3.8513 | 0.22002 | air | asphere |
| 9 | 8.073 | 2.9412 | 1.53391 / 55.9 | element 5, asphere |
| 10 | -4.5384 | 1.10002 | 1.642 / 22 | element 6, asphere |
| 11 | 29.9978 | 0.1 | air |  |
| 12 | infinity | 1 | 1.5168 / 64.2 |  |
| 13 | infinity | 2.76917 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | -3.8594121E-04 | -4.3518574E-03 | 3.1073592E-04 | 6.9542519E-05 | 7.293933E-06 | 3.7845918E-05 | 1.9301682E-05 |
| 7 | -4.1504 | -1.3887809E-02 | -8.8411041E-03 | 5.3214188E-05 | -4.2423141E-04 | 1.2052383E-03 | 5.1109027E-04 | -3.0708602E-04 |
| 8 | 0 | 0 | 1.5011525E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | -1 | -2.0232873E-03 | 1.3362412E-03 | -2.8778408E-03 | 1.5063517E-03 | -3.7590158E-04 | 5.0019241E-05 | 0 |
| 10 | -1 | -1.9079291E-02 | 3.4003563E-02 | -1.8357425E-02 | 6.1921395E-03 | -1.3201558E-03 | 6.2702021E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -1.2575834E-05 |
| 7 | 2.7449176E-05 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.

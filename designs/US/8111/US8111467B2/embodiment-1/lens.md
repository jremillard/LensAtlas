# Camera lens, 8 elements, 4.616 mm, f/3.47

- lens: US8111467B2/embodiment-1
- source: US8111467B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.616
- f_number: 3.47
- half_field_deg: 35.64
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 8
elements and 6 aspheric surfaces. The focal length is 4.616 mm at f/3.47, with a half field of 35.64
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.64 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.991 | 0.52 | 1.92286 / 20.88 | element 1 |
| 2 | 8.288 | 1.155 | air |  |
| 3 | infinity | 5.9 | 1.7589 / 43.93 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 8.528 | 1.594 | 1.77377 / 47.17 | element 2, asphere |
| 6 | -15.074 | 0.3 | air | asphere |
| 7 | 25.8 | 0.38 | 1.83481 / 42.72 | element 3 |
| 8 | 4.616 | 0.779 | air |  |
| 9 | -5.502 | 0.33 | 1.7725 / 49.62 | element 4 |
| 10 | 9.595 | 0.754 | 1.94595 / 17.98 | element 5 |
| 11 | -65.051 | 3.871 | air |  |
| 12 | 6.541 | 1.078 | 1.4971 / 81.56 | element 6, asphere |
| 13 | -17.855 | 0.674 | air | asphere |
| 14 | infinity | 5.086 | air | stop |
| 15 | 4.137 | 1.525 | 1.4971 / 81.56 | element 7, asphere |
| 16 | -12.618 | 0.48 | air | asphere |
| 17 | 5.146 | 0.4 | 1.94595 / 17.98 | element 8 |
| 18 | 3.166 | 6.483 | air |  |
| 19 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.9102 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.18865E-04 | 2.18653E-05 | -1.79184E-06 | 1.20754E-07 |
| 6 | 0 | 2.81187E-05 | 3.29931E-05 | -2.77126E-06 | 1.61242E-07 |
| 12 | 0 | -4.77065E-04 | -2.29241E-04 | 6.68947E-05 | -8.32781E-06 |
| 13 | 0 | 4.95287E-04 | -2.40141E-04 | 6.73197E-05 | -8.10232E-06 |
| 15 | 0 | -1.27021E-03 | -2.48685E-04 | 5.54311E-05 | -8.25283E-06 |
| 16 | 0 | 1.41726E-03 | -2.22841E-04 | 4.9901E-05 | -7.9276E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.616 | mm | 0.0185 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08111467-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 17: 1.94595 here, 1.92286 there.

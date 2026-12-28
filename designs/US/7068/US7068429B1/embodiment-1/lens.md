# Camera lens, 10 elements, 6.35 mm, f/3.63

- lens: US7068429B1/embodiment-1
- source: US7068429B1
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.35
- f_number: 3.63
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Zoom optical system with a vibration
correction function and imaging device using the zoom optical system". It has 10 elements and 4
aspheric surfaces. The focal length is 6.35 mm at f/3.63, with a half field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.0148 | 0.85 | 1.92286 / 20.9 | element 1 |
| 2 | 13.0772 | 3.04 | air |  |
| 3 | infinity | 11 | 1.83481 / 42.7 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 22.3889 | 3.12 | 1.72916 / 54.7 | element 2 |
| 6 | -33.8422 | 0.1 | air |  |
| 7 | 19.5591 | 2.04 | 1.72916 / 54.7 | element 3 |
| 8 | 34.3361 | 1 | air |  |
| 9 | -20.6119 | 0.65 | 1.7725 / 49.6 | element 4 |
| 10 | 7.1771 | 1.2 | air |  |
| 11 | -18.0172 | 0.61 | 1.51742 / 52.4 | element 5 |
| 12 | 6.6697 | 1.77 | 1.84666 / 23.8 | element 6 |
| 13 | 36.3807 | 9.41 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 8.4868 | 1.7 | 1.50842 / 56.4 | element 7, asphere |
| 16 | -49.7302 | 4.87 | air | asphere |
| 17 | 8.2163 | 0.84 | 1.92286 / 18.9 | element 8 |
| 18 | 5 | 2.95 | 1.48749 / 70.2 | element 9 |
| 19 | -15.1293 | 2.63 | air |  |
| 20 | -22.3944 | 1.1 | 1.56865 / 58.6 | element 10, asphere |
| 21 | -1077530.8 | 6.92 | air | asphere |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.0088 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.1903279 | 6.6954749E-05 | 2.9300223E-06 | 7.4788973E-07 | -5.0481388E-09 |
| 16 | 0.0034934 | 3.732386E-04 | 9.4279759E-06 | 2.2432608E-07 | 1.1208807E-08 |
| 20 | 0.0707123999999999 | 1.0623578E-04 | -4.7518657E-06 | 1.5313145E-07 | 9.5552489E-09 |
| 21 | -0.4372074 | 4.1474356E-04 | -1.1474039E-05 | 4.8270807E-07 | -1.8943477E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.35 | mm | 0.0254 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07068429-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 21: inf here, 1.07753e+06 there.

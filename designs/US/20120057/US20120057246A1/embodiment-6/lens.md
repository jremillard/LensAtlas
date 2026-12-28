# Zoom lens, 9 elements, 20.59 mm, f/3.54

- lens: US20120057246A1/embodiment-6
- source: US20120057246A1
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.59
- f_number: 3.54
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "COMPACT ZOOM LENS". It has 9 elements
and one aspheric surface. The focal length is 20.59 mm at f/3.54, with a half field of 37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.963 | 1.2 | 1.7433 / 49.2 | element 1 |
| 2 | 14.414 | 5.92 | air |  |
| 3 | -113.829 | 1.2 | 1.65844 / 50.9 | element 2 |
| 4 | 44.93 | 0.22 | air |  |
| 5 | 25.485 | 2.36 | 1.92286 / 20.9 | element 3 |
| 6 | 52.044 | 20.389 | air |  |
| 7 | 31.391 | 2.39 | 1.48749 / 70.4 | element 4 |
| 8 | -29.962 | 0.4 | air |  |
| 9 | 16.36 | 3.36 | 1.70154 / 41.1 | element 5 |
| 10 | -43.72 | 0.67 | 1.84666 / 23.8 | element 6 |
| 11 | 27.117 | 2.1 | air |  |
| 12 | infinity | 2.892 | air | stop |
| 13 | -34.062 | 0.9 | 1.497 / 81.6 | element 7 |
| 14 | 34.062 | 6.157 | air |  |
| 15 | 40.498 | 3.5 | 1.58913 / 61.1 | element 8 |
| 16 | -20.646 | 1.75 | air | asphere |
| 17 | -21.829 | 1.6 | 1.60342 / 38 | element 9 |
| 18 | -50.887 | 21.677 | air |  |
| 19 | infinity | 2 | 1.5168 / 64.2 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 1.736655 | 7.058302E-05 | 2.07556E-07 | 1.363424E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.59 | mm | 0.0824 | printed | the lens table of Embodiment 6 |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 6 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20120057246_Example06P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The patent also prints the spaces of the other zoom positions: d6 = 20.389, 6.808, 1.502, 23.688,
  10.107, 4.801; d12 = 2.892, 5.023, 7.45, 2.892, 5.023, 7.45; d14 = 6.157, 4.027, 1.6, 6.157,
  4.027, 1.6; d18 = 21.677, 31.994, 41.152, 21.677, 31.994, 41.152.

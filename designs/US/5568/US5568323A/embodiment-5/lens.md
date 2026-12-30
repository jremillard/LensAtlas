# Camera lens, 14 elements, 29 mm, f/2.8

- lens: US5568323A/embodiment-5
- source: US5568323A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29
- f_number: 2.8
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements
and one aspheric surface. The focal length is 29 mm at f/2.8, with a half field of 37.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.563 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 29.371 | 9.9 | air | asphere |
| 3 | 589.333 | 2 | 1.72916 / 54.7 | element 2 |
| 4 | 57.844 | 0.55 | air |  |
| 5 | 45.772 | 5.12 | 1.84666 / 23.9 | element 3 |
| 6 | 117.239 | 45.91 | air |  |
| 7 | 2292.096 | 5.9 | 1.7725 / 49.6 | element 4 |
| 8 | -37.764 | 1.5 | 1.68893 / 31.1 | element 5 |
| 9 | -170.564 | 0.1 | air |  |
| 10 | 37.431 | 1.7 | 1.80518 / 25.4 | element 6 |
| 11 | 24.023 | 8 | 1.48749 / 70.2 | element 7 |
| 12 | 114.789 | 0.1 | air |  |
| 13 | 44.002 | 4.8 | 1.7725 / 49.6 | element 8 |
| 14 | 292.417 | 2.15 | air |  |
| 15 | infinity | 1.52 | air | stop |
| 16 | -21691.817 | 3.3 | 1.84666 / 23.9 | element 9 |
| 17 | -41.191 | 1.5 | 1.7432 / 49.3 | element 10 |
| 18 | 66.539 | 3 | air |  |
| 19 | -37.044 | 1.63 | 1.8061 / 40.9 | element 11 |
| 20 | -67.314 | 15.54 | air |  |
| 21 | -180.116 | 5 | 1.5924 / 68.3 | element 12 |
| 22 | -27.614 | 0.1 | air |  |
| 23 | 63.29 | 5 | 1.5924 / 68.3 | element 13 |
| 24 | -92.026 | 2.47 | air |  |
| 25 | -28.946 | 1.5 | 1.76182 / 26.5 | element 14 |
| 26 | -111.878 | 39.8614 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1 | 2.9616E-06 | 6.2403E-10 | 1.5674E-12 | -2.0023E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29 | mm | 0.116 | printed | the lens table of Embodiment 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 2, K. The patent prints -0.10000 without a power of ten, while its
  other numbers are written like "0.1 x 10^n". With K = -1 the blur on the axis is about 5 times
  smaller, and over the field about 28 times.
- A program found the lens in the text of the patent with the help of the Zemax file
  `US005568323_Example05P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.

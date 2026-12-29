# Zoom lens, 21 elements, 71.4 mm, f/2.9

- lens: US6693750B2/example-1
- source: US6693750B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.4
- f_number: 2.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 21 elements with
spherical surfaces only. The focal length is 71.4 mm at f/2.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.2696 | 2.2 | 1.804 / 46.58 | element 1 |
| 2 | 65.921 | 9 | 1.49782 / 82.52 | element 2 |
| 3 | 184.6175 | 0.1 | air |  |
| 4 | 73.1041 | 8.9 | 1.49782 / 82.52 | element 3 |
| 5 | 435.0246 | 14.1595 | air |  |
| 6 | 65.0851 | 1.8 | 1.84666 / 23.78 | element 4 |
| 7 | 51.8175 | 1.92 | air |  |
| 8 | 63.216 | 8.7 | 1.64 / 60.09 | element 5 |
| 9 | 1772.4929 | 2.52314 | air |  |
| 10 | -1067.204 | 1.9 | 1.741 / 52.67 | element 6 |
| 11 | 34.3923 | 6.835 | air |  |
| 12 | -61.8566 | 1.8 | 1.48749 / 70.41 | element 7 |
| 13 | 39.434 | 7 | 1.80518 / 25.43 | element 8 |
| 14 | -223.2401 | 1.803 | air |  |
| 15 | -64.5266 | 1.9 | 1.8044 / 39.59 | element 9 |
| 16 | 872.3457 | 34.06279 | air |  |
| 17 | -599.1428 | 3.9 | 1.49782 / 82.52 | element 10 |
| 18 | -73.5485 | 0.2 | air |  |
| 19 | 93.8405 | 8 | 1.49782 / 82.52 | element 11 |
| 20 | -48.567 | 2 | 1.741 / 52.67 | element 12 |
| 21 | -149.5043 | 7.92945 | air |  |
| 22 | infinity | 1 | air | stop |
| 23 | 117.0055 | 2 | 1.80518 / 25.43 | element 13 |
| 24 | 44.695 | 7 | 1.6968 / 55.52 | element 14 |
| 25 | -325.3499 | 0.1 | air |  |
| 26 | 76.1777 | 3.5 | 1.603 / 65.47 | element 15 |
| 27 | 152.3247 | 19 | air |  |
| 28 | infinity | 1.6216 | air |  |
| 29 | 376.5966 | 3.8 | 1.84666 / 23.78 | element 16 |
| 30 | -57.886 | 1.5 | 1.741 / 52.67 | element 17 |
| 31 | 50.043 | 3.9 | air |  |
| 32 | -246.5579 | 1.5 | 1.741 / 52.67 | element 18 |
| 33 | 102.2448 | 2.6784 | air |  |
| 34 | infinity | 4 | air |  |
| 35 | -427.7771 | 4 | 1.49782 / 82.52 | element 19 |
| 36 | -58.2736 | 0.1 | air |  |
| 37 | 68.1118 | 7.5 | 1.741 / 52.67 | element 20 |
| 38 | -60.14 | 2 | 1.84666 / 23.78 | element 21 |
| 39 | -641.0882 | 66.21049 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.4 | mm | 0.286 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 66.21049 | mm | 0.265 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US006693750_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The patent also prints the spaces of the other zoom positions: d5 = 14.1595, 14.1595, 14.1595; d9
  = 2.52314, 17.06549, 31.15139; d16 = 34.06279, 25.29743, 1.96176; d21 = 7.92945, 2.15247,
  11.40223.
- Field: the plots of the patent are labelled up to this height.

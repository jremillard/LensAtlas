# Camera lens, 7 elements, 10.64 mm, f/3.54

- lens: US7139129B2/example-1
- source: US7139129B2
- example: Example 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.64
- f_number: 3.54
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking apparatus". It has
7 elements and 7 aspheric surfaces. The focal length is 10.64 mm at f/3.54.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.214 | 1.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 6.703 | 3.5 | air | asphere |
| 3 | 11.18 | 2.4 | 1.62017 / 24.01 | element 2, asphere |
| 4 | 23.002 | 6.886 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 7.118 | 3.5 | 1.83481 / 42.72 | element 3 |
| 7 | -12.681 | 0.01 | 1.514 / 42.83 | element 4 |
| 8 | -12.681 | 1.2 | 1.80518 / 25.46 | element 5 |
| 9 | 8.691 | 1.2 | air |  |
| 10 | 5.234 | 1.8 | 1.53048 / 55.72 | element 6, asphere |
| 11 | 6.338 | 8.076 | air | asphere |
| 12 | 19.777 | 2.6 | 1.53048 / 55.72 | element 7, asphere |
| 13 | -33.303 | 3.106 | air | asphere |
| 14 | infinity | 1 | 1.54426 / 69.6 |  |
| 15 | infinity | 1.0736 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.5827515E-04 | -1.9707352E-05 | 2.7504984E-07 | -1.8864547E-09 |
| 2 | 0 | 5.2332489E-04 | -7.7608889E-06 | -6.5727495E-07 | 0 |
| 3 | 0 | 1.5198955E-05 | 4.7645959E-06 | -2.109283E-07 | 0 |
| 10 | 0 | -4.0606058E-04 | -5.054204E-05 | -6.9204997E-06 | 0 |
| 11 | 0 | 1.767578E-03 | -6.9367389E-06 | -1.0756071E-05 | 0 |
| 12 | 0 | -5.3378966E-04 | 4.0002221E-05 | -1.5785796E-06 | 0 |
| 13 | 0 | -4.4715137E-04 | 6.0968912E-06 | 1.1947368E-06 | -7.4835983E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.64 | mm | 0.0426 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US07139129-1.ZMX` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.53048 here, 1.53373 there; index of
  surface 9: 1.53048 here, 1.53373 there; index of surface 11: 1.53048 here, 1.53373 there;
  thickness of surface 12: 3.106 here, 4.15089 there.
- Field: the plots of the patent are labelled up to this height.

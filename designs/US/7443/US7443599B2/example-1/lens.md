# Zoom lens, 8 elements, 11.04 mm, f/5.9

- lens: US7443599B2/example-1
- source: US7443599B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.04
- f_number: 5.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Magnification varying optical system and
image taking apparatus". It has 8 elements and 7 aspheric surfaces. The focal length is 11.04 mm at
f/5.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.8.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.49 | 0.7 | 1.91048 / 31.32 | element 1 |
| 2 | 4.371 | 1.742 | air |  |
| 3 | infinity | 5 | 1.91048 / 31.32 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | infinity | 0.61 | 1.53431 / 48.84 | element 2 |
| 6 | 6.207 | 1.042 | 1.93323 / 20.88 | element 3 |
| 7 | 13.811 | 0.5 | air |  |
| 8 | infinity | 0.01 | air | stop |
| 9 | 3.629 | 1.54 | 1.59142 / 61.25 | element 4, asphere |
| 10 | -39.845 | 0.245 | air | asphere |
| 11 | 15.321 | 0.61 | 1.91048 / 31.32 | element 5 |
| 12 | 3.282 | 1.799 | 1.59142 / 61.25 | element 6 |
| 13 | -10.094 | 4.044 | air | asphere |
| 14 | -10.835 | 0.7 | 1.83972 / 37.28 | element 7, asphere |
| 15 | 9.346 | 5.892 | air | asphere |
| 16 | -54.796 | 1.174 | 1.60783 / 28.3 | element 8, asphere |
| 17 | -6.058 | 0.3 | air | asphere |
| 18 | infinity | 0.5 | 1.51872 / 64.2 |  |
| 19 | infinity | 0.3949 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -2.017437E-03 | 3.292056E-04 | -1.3486729E-04 | 7.9547726E-06 |
| 10 | 0 | 2.572514E-04 | 5.5210656E-04 | -2.6707073E-04 | 2.439427E-05 |
| 13 | 0 | 2.908607E-03 | -4.3441258E-04 | 3.7963307E-04 | -4.6505203E-05 |
| 14 | 0 | -6.1190375E-03 | 3.3172416E-03 | -7.2960722E-04 | 3.1793106E-05 |
| 15 | 0 | -4.6294312E-03 | 3.5502266E-03 | -7.0774457E-04 | 4.2497607E-05 |
| 16 | 0 | 1.6073875E-03 | 1.1637869E-04 | 3.1835839E-05 | -1.7113415E-07 |
| 17 | 0 | 7.5413753E-03 | 1.2754936E-04 | -9.3628145E-05 | 1.1323149E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.04 | mm | 0.0442 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed.
- A program found the lens in the text of the patent with the help of the Zemax file
  `US07443599-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
- Field: the plots of the patent are labelled up to this height.
- Index: the patent says that the index is at the d line, but 6 of the 7 materials are known glasses
  or plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.51872 is the glass or plastic with 1.51680 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.

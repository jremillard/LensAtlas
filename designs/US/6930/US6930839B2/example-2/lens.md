# Zoom lens, 6 elements, 5.6 to 16.1 mm, f/2.95 to 4.45

- lens: US6930839B2/example-2
- source: US6930839B2
- example: Example 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 16.1
- f_number: 2.95 to 4.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens device". It has 6 elements and 6
aspheric surfaces. The focal length is 5.6 to 16.1 mm at f/2.95 to 4.45. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d7 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.95 | 20.351 | 6.049 | 0.8 | 0.9981267 |
| 2 | 12.9 | 4.01 | 5.732 | 6.611 | 9.345 | 0.9976419 |
| 3 | 16.1 | 4.45 | 3.353 | 6.879 | 13.337 | 0.9981483 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24 | 1.2 | 1.4931 / 83.58 | element 1, asphere |
| 2 | 8.123 | d2 | air | asphere |
| 3 | 6.991 | 2.638 | 1.72375 / 52.66 | element 2 |
| 4 | -34.74 | 0.9 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | -9.988 | 0.8 | 1.84666 / 23.82 | element 3, asphere |
| 7 | 247.216 | d7 | air | asphere |
| 8 | 16.911 | 1.806 | 1.77436 / 48.39 | element 4 |
| 9 | -46.007 | d9 | air |  |
| 10 | 9.008 | 0.8 | 1.84666 / 23.82 | element 5 |
| 11 | 4.749 | 0.301 | air |  |
| 12 | 5.048 | 3.555 | 1.5251 / 56.38 | element 6, asphere |
| 13 | 21.908 | 0.8 | air | asphere |
| 14 | infinity | 2 | 1.5168 / 64.2 | plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.3439E-05 | 6.8501E-06 | -6.6696E-08 | -1.7038E-10 |
| 2 | 0 | -4.7028E-04 | 6.9477E-07 | 6.6535E-07 | -1.58E-08 |
| 6 | 0 | 5.9417E-04 | 4.6685E-05 | -7.7214E-06 | 3.9203E-07 |
| 7 | 0 | 1.2314E-03 | 8.0651E-05 | -1.0222E-05 | 5.547E-07 |
| 12 | 0 | -5.9528E-04 | -1.0325E-05 | -1.417E-07 | -3.1345E-07 |
| 13 | 0 | -5.5636E-04 | 1.3842E-04 | -2.0578E-05 | 3.6116E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.0224 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 12.9 | mm | 0.0516 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 16.1 | mm | 0.0644 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US06930839-2.ZMX` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.4931 here, 1.49782 there; index of
  surface 3: 1.72375 here, 1.726 there; index of surface 7: 1.77436 here, 1.7725 there; thickness of
  surface 8: 0.8 here, 0.606657 there.
- Field: the plots of the patent are labelled up to this height.
- The same lens is printed in US7042650B2.

# Zoom lens, 12 elements, 6.45 mm, f/3.67

- lens: US7227706B2/example-1
- source: US7227706B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.45
- f_number: 3.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking lens apparatus". It
has 12 elements and 5 aspheric surfaces. The focal length is 6.45 mm at f/3.67.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.78.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.022 | 0.8 | 1.66548 / 55.14 | element 1 |
| 2 | 7.2 | 2.366 | air | asphere |
| 3 | infinity | 8 | 2.0033 / 28.27 |  |
| 4 | infinity | 1.06 | air |  |
| 5 | -204.085 | 0.85 | 1.48749 / 70.44 | element 2 |
| 6 | 10.878 | 0.01 | 1.514 / 42.83 | element 3 |
| 7 | 10.878 | 1.321 | 1.84863 / 31.32 | element 4 |
| 8 | 33.417 | 14.48 | air |  |
| 9 | infinity | 0.8 | air | stop |
| 10 | 10.5 | 1.591 | 1.73739 / 52.16 | element 5 |
| 11 | -21.318 | 1.021 | air |  |
| 12 | -9.125 | 1.134 | 1.62689 / 32.84 | element 6 |
| 13 | 12.736 | 0.01 | 1.514 / 42.83 | element 7 |
| 14 | 12.736 | 2.861 | 1.49865 / 68.85 | element 8 |
| 15 | -8.246 | 0.1 | air |  |
| 16 | 20.141 | 0.8 | 1.53048 / 55.72 | element 9 |
| 17 | 11.199 | 1.796 | air | asphere |
| 18 | -7.396 | 1 | 1.53048 / 55.72 | element 10, asphere |
| 19 | -11.214 | 2.058 | air | asphere |
| 20 | 21.188 | 1.848 | 1.53048 / 55.72 | element 11, asphere |
| 21 | -15.855 | 0.808 | air |  |
| 22 | -13.082 | 0.8 | 1.8156 / 24.2 | element 12 |
| 23 | -14.804 | 7.188 | air |  |
| 24 | infinity | 0.5 | 1.54426 / 69.6 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -8.351E-05 | -5.402E-06 | -1.945E-08 | 3.76E-09 | -1.105E-10 |
| 17 | 0 | 4.554E-04 | 4.665E-06 | 1.268E-06 | -7.947E-08 | 2.47E-09 |
| 18 | 0 | 1.371E-03 | -1.26E-05 | 6.382E-06 | -9.102E-07 | 3.224E-08 |
| 19 | 0 | 1.11E-03 | -1.78E-05 | 5.077E-06 | -6.347E-07 | 1.957E-08 |
| 20 | 0 | -5.904E-05 | 5.662E-06 | -4.165E-07 | 1.03E-08 | -1.672E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.45 | mm | 0.0258 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.8 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07227706-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
- Field: the plots of the patent are labelled up to this height.

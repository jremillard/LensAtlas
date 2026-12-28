# Zoom lens, 19 elements, 17.5 mm, f/4.1

- lens: US7804652B2/embodiment-4
- source: US7804652B2
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.5
- f_number: 4.1
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 19 elements and 2
aspheric surfaces. The focal length is 17.5 mm at f/4.1, with a half field of 40.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: in the space behind surface 22. The lens table prints only the whole space. The Zemax file has the
  stop 1.41 behind surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 285.09 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 96.239 | 5.19 | 1.713 / 53.9 | element 2 |
| 3 | 3559.161 | 0.1 | air |  |
| 4 | 49.493 | 5.49 | 1.7725 / 49.6 | element 3 |
| 5 | 106.028 | 3.1 | air |  |
| 6 | 199.217 | 0.1 | 1.527 / 43.7 | element 4, asphere |
| 7 | 94.524 | 1.2 | 1.804 / 46.6 | element 5 |
| 8 | 14.703 | 5.47 | air |  |
| 9 | -91.784 | 1 | 1.804 / 46.6 | element 6 |
| 10 | 40.312 | 1.27 | air |  |
| 11 | -792.605 | 0.9 | 1.834 / 37.2 | element 7 |
| 12 | 72.794 | 0.15 | air |  |
| 13 | 30.191 | 6.49 | 1.5927 / 35.3 | element 8 |
| 14 | -30.191 | 1.04 | air |  |
| 15 | -18.411 | 1 | 1.804 / 46.6 | element 9 |
| 16 | 1216.028 | 2.3 | 1.78472 / 25.7 | element 10 |
| 17 | -33.13 | 16.92 | air |  |
| 18 | 48.029 | 3.67 | 1.56732 / 42.8 | element 11 |
| 19 | -29.724 | 0.1 | air |  |
| 20 | 32.462 | 4.53 | 1.58913 / 61.2 | element 12 |
| 21 | -22.857 | 1 | 1.80518 / 25.4 | element 13 |
| 22 | 212.245 | 3.97 | air |  |
| 23 | -31.431 | 2.8 | 1.84666 / 23.8 | element 14 |
| 24 | -14.123 | 1 | 1.804 / 46.6 | element 15 |
| 25 | 1587.5 | 13.39 | air |  |
| 26 | 43.935 | 4.56 | 1.48749 / 70.2 | element 16 |
| 27 | -33.898 | 0.1 | air |  |
| 28 | -7107.317 | 0.1 | 1.52972 / 42.7 | element 17, asphere |
| 29 | -206.329 | 1 | 1.80518 / 25.4 | element 18 |
| 30 | 35.46 | 5.23 | 1.48749 / 70.2 | element 19 |
| 31 | -33.899 | 39.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 2.3425E-05 | -5.5109E-08 | 1.3114E-10 |
| 28 | 0 | -1.9525E-05 | -9.1623E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.5 | mm | 0.07 | printed | the lens table of Embodiment 4 |
| bf | paraxial focus from the last surface of the table |  | 39.04 | mm | 0.156 | printed | the lens table of Embodiment 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007804652_Example04P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.

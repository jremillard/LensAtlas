# Zoom lens, 3 elements, 3.2 mm, f/2.8

- lens: US7085067B2/embodiment-1
- source: US7085067B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.2
- f_number: 2.8
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 3 elements and 5
aspheric surfaces. The focal length is 3.2 mm at f/2.8, with a half field of 37.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.149 | 1 | 1.49176 / 57.4 | element 1, asphere |
| 2 | 3.273 | 2.81 | air |  |
| 3 | 1.943 | 1.77 | 1.48749 / 70.2 | element 2, stop, asphere |
| 4 | -8.39 | 1.2 | air | asphere |
| 5 | 28.031 | 1 | 1.49176 / 57.4 | element 3, asphere |
| 6 | -23.146 | 2.05 | air | asphere |
| 7 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 8 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 8.089E-04 | 1.8554E-04 | -2.5309E-05 |
| 3 | 0 | -8.8931E-03 | 2.2701E-03 | 0 |
| 4 | 0 | 1.9638E-02 | 0 | 8.1377E-03 |
| 5 | 0 | -6.4072E-03 | 0 | -4.8617E-04 |
| 6 | 0 | 1.9293E-02 | 0 | -6.0999E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07085067-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
- The patent prints a back focus of 2.05 in front of the plate, which puts the image right behind
  the plate.

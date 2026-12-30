# Reproduction lens, 2 elements, 24.81 mm, f/4

- lens: US5677798A/embodiment-8
- source: US5677798A
- example: Embodiment 8 in text.md
- type: reproduction lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 24.81
- f_number: 4
- magnification: -0.113
- wavelength_um: 0.567
- reading: AI

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image forming lens
system". It has 2 elements and 2 aspheric surfaces. The focal length is 24.81 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.567 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 243.979 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 12.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.4 | 5.4 | 1.73065 / 54.7 | element 1 |
| 2 | 8.93 | 1.55 | air |  |
| 3 | infinity | 1.9 | air | stop |
| 4 | -11 | 4.74 | 1.58761 / 29.9 | element 2, asphere |
| 5 | -10.9 | 15.4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0.33 | -1.39E-03 | -6.19E-05 | 2.32E-06 | -9.93E-07 | 0 |
| 5 | -0.65 | -3.91E-04 | -1.57E-05 | 4.93E-07 | -1.8E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.81 | mm | 0.0992 | printed | Embodiment 8 in text.md |
| bf | paraxial image distance from the last surface |  | 15.4 | mm | 0.14886 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the stop apart: from surface 4 on its surface numbers are one lower.
- Object distance: calculated from the printed magnification, like the distance of the image.
- The printed departures of the aspheres from their spheres follow from the printed terms to about
  0.003 mm.
- The printed back focal distance, 15.40 mm, is that of the image at the printed magnification.
- The text prints A6 of the last surface as "-0.15700 .times 10^-4": a damaged multiplication sign.
- The table was read by an AI from the text of the patent and traced before it was taken.

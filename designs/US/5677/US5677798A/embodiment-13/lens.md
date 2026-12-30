# Reproduction lens, 2 elements, 25.06 mm, f/4

- lens: US5677798A/embodiment-13
- source: US5677798A
- example: Embodiment 13 in text.md
- type: reproduction lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 25.06
- f_number: 4
- magnification: -0.112
- wavelength_um: 0.567
- reading: AI

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image forming lens
system". It has 2 elements and 3 aspheric surfaces. The focal length is 25.06 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.567 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 252.407 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 12.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.716 | 5.78 | 1.59021 / 61.2 | element 1, asphere |
| 2 | 9.026 | 1 | air |  |
| 3 | infinity | 2.58 | air | stop |
| 4 | -14.801 | 3.82 | 1.49271 / 57.4 | element 2, asphere |
| 5 | -16.146 | 14.31134 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -2.6041E-05 | -1.0608E-06 | -6.9832E-08 | 0 | 0 |
| 4 | 0 | -2.5437E-03 | 5.9918E-05 | -8.536E-06 | -5.3534E-07 | 0 |
| 5 | 0 | -8.2273E-04 | -1.2431E-05 | 5.6532E-07 | -3.0394E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.06 | mm | 0.1 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the stop apart: from surface 4 on its surface numbers are one lower.
- Object distance: calculated from the printed magnification, like the distance of the image.
- The printed departures of the aspheres from their spheres follow from the printed terms to about
  0.003 mm.
- Bf: the printed back focus, 9.31, fits neither an object at infinity (11.50) nor the printed
  magnification (14.31). The text does not explain it.
- The aspheric terms are headed NO.1, NO.4 and NO.5. The table marks surfaces 1, 3 and 4, and the
  printed departures at h = 3.15 and 5.03 mm fit those.
- The table was read by an AI from the text of the patent and traced before it was taken.

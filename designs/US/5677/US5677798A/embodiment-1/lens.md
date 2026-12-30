# Reproduction lens, 2 elements, 24.88 mm, f/4

- lens: US5677798A/embodiment-1
- source: US5677798A
- example: Embodiment 1 in text.md
- type: reproduction lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 24.88
- f_number: 4
- magnification: -0.112
- wavelength_um: 0.567
- reading: AI

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image forming lens
system". It has 2 elements and 2 aspheric surfaces. The focal length is 24.88 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.567 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 245.981 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 12.1.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5 | 5.39 | 1.77424 / 49.6 | element 1 |
| 2 | 8.25 | 2.1 | air |  |
| 3 | infinity | 1.76 | air | stop |
| 4 | -8.736 | 4 | 1.49271 / 57.4 | element 2, asphere |
| 5 | -8 | 15.56753 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -2.2977E-03 | 1.0043E-04 | -3.8115E-05 | 9.813E-07 | 0 |
| 5 | 0 | -4.5972E-04 | -3.8027E-05 | 1.891E-06 | -8.9392E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.88 | mm | 0.0995 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the stop apart: from surface 4 on its surface numbers are one lower.
- Object distance: calculated from the printed magnification, like the distance of the image.
- The printed departures of the aspheres from their spheres follow from the printed terms to about
  0.003 mm.
- Bf: the printed back focus, 14.11, fits neither an object at infinity (12.78) nor the printed
  magnification (15.57). The text does not explain it.
- The table was read by an AI from the text of the patent and traced before it was taken.

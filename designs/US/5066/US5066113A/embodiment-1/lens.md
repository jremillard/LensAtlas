# Projection lens, 8 elements, 175.4 mm, f/1.25

- lens: US5066113A/embodiment-1
- source: US5066113A
- example: Embodiment 1 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 175.4
- f_number: 1.25
- half_field_deg: 25
- magnification: 0.0349
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Nikon Corporation from the patent "Projecting lens". It has 8 elements and 4
aspheric surfaces. The focal length is 175.4 mm at f/1.25, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 5275.18 from surface 1.
- Stop: 14.4 behind surface 6, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.255 | 25.7 | 1.62286 / 60.1 | element 1 |
| 2 | 211.484 | 3.56 | air |  |
| 3 | 169.503 | 5 | 1.73432 / 28.1 | element 2 |
| 4 | 112.869 | 9 | air |  |
| 5 | 116.966 | 30.7 | 1.49354 / 57.2 | element 3, asphere |
| 6 | 135.009 | 43.6 | air | asphere |
| 7 | 143.609 | 44 | 1.62286 / 60.1 | element 4 |
| 8 | -119.016 | 7 | 1.81265 / 25.3 | element 5 |
| 9 | -179.411 | 6 | air |  |
| 10 | 135.4 | 10 | 1.73432 / 28.1 | element 6 |
| 11 | 112.605 | 22.5 | air |  |
| 12 | 562.17 | 22 | 1.49354 / 57.2 | element 7, asphere |
| 13 | -642 | 39.74 | air | asphere |
| 14 | -80.551 | 7 | 1.62409 / 36.1 | element 8 |
| 15 | infinity | 21 | 1.4349 / 56.3 | plate |
| 16 | infinity | 7 | 1.53604 / 51.3 | plate |
| 17 | infinity | -0.0009178146 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | -2.251E-08 | 1.125E-11 | -7.886E-15 | 6.228E-19 |
| 6 | -0.1473 | 4.705E-08 | 1.871E-11 | -9.903E-15 | 1.054E-18 |
| 12 | -10.9 | -7.093E-09 | -3.989E-12 | -8.666E-15 | 7.785E-20 |
| 13 | 47.68 | 9.387E-08 | -2.129E-11 | -2.33E-15 | 3.893E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 175.4 | mm | 0.702 | printed | Embodiment 1 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.0349 |  | 0.0005 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls k the cone constant. Real rays show that it is 1 + K, as in the other
  embodiments: the light on the axis is then sharp, with the printed numbers as K it is spread over
  3 mm.
- The patent prints the projecting magnification -28.65 and counts from the screen. Here it is
  1/28.65. The object distance is calculated from it; the picture tube then lies exactly on the last
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Stop: the text says that the diaphragm is between the first and the second lens group, but this
  embodiment has no number for it. The fourth embodiment, which has nearly the same lens, prints
  14.4 mm behind surface 6.

# Camera lens, 2 elements, 1.67 mm, f/2

- lens: US6671105B2/embodiment-2
- source: US6671105B2
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.67
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Image pickup lens system". It has 2 elements
and 2 aspheric surfaces. The focal length is 1.67 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.05.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | -30.971 | 0.85 | 1.52 / 56 | element 1, asphere |
| 3 | -0.851 | 0 | air | asphere |
| 4 | infinity | 0.7 | 1.52 / 64.2 | element 2 |
| 5 | infinity | 1.221808 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -4.680585E-01 | 7.754132E-01 | -5.542358E+00 |
| 3 | -0.9283173 | -1.199533E-01 | -1.180505E-01 | -4.081729E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.67 | mm | 0.01 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the back focus as 1.2213 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

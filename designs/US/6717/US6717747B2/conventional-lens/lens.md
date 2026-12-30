# Camera lens, 3 elements, 4.1239 mm

- lens: US6717747B2/conventional-lens
- source: US6717747B2
- example: Conventional lens (figure 1) in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1239
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Image pickup lens". It has 3 elements and 2
aspheric surfaces. The focal length is 4.1239 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.629 | air | stop |
| 2 | 49.774 | 2.871 | 1.584 / 31 | element 1, asphere |
| 3 | -2.477 | 1 | air | asphere |
| 4 | infinity | 0.75 | 1.517 / 64 | element 2 |
| 5 | infinity | 0.25 | air |  |
| 6 | infinity | 1.2 | 1.517 / 64 | element 3 |
| 7 | infinity | 1.50078 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 1468.005 | -1.31273E-02 | -7.674194E-03 |
| 3 | -1.315709 | -4.2635E-02 | -1.495094E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance | from the last surface | 1.518 | mm | 0.02 | printed | the table of the conventional lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

# Camera lens, 3 elements, 100 mm, f/4

- lens: US5606461A/embodiment-4
- source: US5606461A
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Behind stop triplet lens". It has 3 elements and
1 aspheric surface. The focal length is 100 mm at f/4, with a half field of 32.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.8724 | 9.2753 | 1.78797 / 47.53 | element 1 |
| 2 | 76.0374 | 2.6087 | air |  |
| 3 | -112.759 | 3.4782 | 1.58518 / 30.24 | element 2, asphere |
| 4 | 25.9564 | 4.7826 | air |  |
| 5 | 59.2346 | 5.5072 | 1.53636 / 40.57 | element 3 |
| 6 | -59.2346 | 2.8985 | air |  |
| 7 | infinity | 77.187 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -8.47 | 5.141E-07 | 8.206E-10 | -4.966E-12 | 6.634E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 77.187 | mm | 0.6 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 + K. The table has K.
- The line with the terms gives the radius as 112.7590 without its minus sign; the table has
  -112.7590.
- The table was read by an AI from the text of the patent and traced before it was taken.

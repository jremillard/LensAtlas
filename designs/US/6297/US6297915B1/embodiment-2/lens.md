# Camera lens, 2 elements, 2.866 mm, f/2.22

- lens: US6297915B1/embodiment-2
- source: US6297915B1
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.866
- f_number: 2.22
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Image pickup lens". It has 2 elements and 2
aspheric surfaces. The focal length is 2.866 mm at f/2.22, with a half field of 41.8 degrees.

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
- Half field: 41.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 6.572 | 2.8 | 1.5837 / 30.7 | element 1, asphere |
| 3 | -1.892 | 1.8 | air | asphere |
| 4 | infinity | 0.71 | 1.572 / 38 | element 2 |
| 5 | infinity | 0.1645619 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -22.38623 | 0 | 0 |
| 3 | -2.369846 | -2.295363E-02 | 2.690089E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.866 | mm | 0.0115 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed image distance is 0.1846 mm. It is the best focus and lies 0.02 mm behind the paraxial
  focus that stands in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.

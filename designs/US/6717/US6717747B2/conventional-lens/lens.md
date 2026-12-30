# Camera lens, 3 elements, 4.1239 mm, f/2.2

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
- f_number: 2.2
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Image pickup lens". It has 3 elements and 2
aspheric surfaces. The focal length is 4.1239 mm
at f/2.2, with a half field of 30 degrees.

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
- Half field: 30 degrees.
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
| 3 | -1.315709 | -4.2635E-03 | -1.495094E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance | from the last surface | 1.518 | mm | 0.02 | printed | the table of the conventional lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints f = 4.10 mm, F = 2.2 and a full angle of 60.0 degrees above the table. The table
  itself gives 4.124 mm, so the printed focal length is not compared.
- Misprint corrected: `A` (A4) of surface 3 is printed as -4.2635e-2. With it the lens has a spot
  of light 0.4 mm wide on the axis; with -4.2635e-3 it is 0.02 mm over the whole field.
- The table was read by an AI from the text of the patent and traced before it was taken.

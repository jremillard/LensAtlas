# Camera lens, 6 elements, 10 mm, f/2.88

- lens: US6865031B2/embodiment-2
- source: US6865031B2
- example: Second Numerical Embodiment in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.88
- half_field_deg: 29.35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Imaging lens system and image taking
apparatus using the same". It has 6 elements and 2 aspheric surfaces. The focal length is 10 mm at
f/2.88, with a half field of 29.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.08 | 1.27 | 1.58313 / 59.4 | element 1 |
| 2 | 4.402 | 0.89 | air | asphere |
| 3 | 6.819 | 2.16 | 1.883 / 40.8 | element 2 |
| 4 | 24.087 | 2.4 | air |  |
| 5 | infinity | 2.21 | air | stop |
| 6 | infinity | 0.7 | air |  |
| 7 | -5.069 | 0.7 | 1.92286 / 18.9 | element 3 |
| 8 | -22.578 | 2.95 | 1.883 / 40.8 | element 4 |
| 9 | -6.26 | 0.13 | air |  |
| 10 | 11.375 | 2.8 | 1.6935 / 53.2 | element 5 |
| 11 | -80.314 | 2.53 | air | asphere |
| 12 | infinity | 2.8 | 1.51633 / 64.1 | element 6 |
| 13 | infinity | 5.426819 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4096 | -1.1475E-04 | 1.9874E-05 | -2.1131E-06 | 7.4768E-08 |
| 11 | -225.6 | 2.3035E-04 | -4.3102E-07 | -9.076E-11 | -3.3782E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | Second Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 5 and 6 are a stop and a stop against stray light; the text does not say which comes
  first. Surface 5 is taken as the aperture stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

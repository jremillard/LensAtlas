# Camera lens, 6 elements, 10 mm, f/2.88

- lens: US6865031B2/embodiment-5
- source: US6865031B2
- example: Fifth Numerical Embodiment in text.md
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
| 1 | 18.284 | 1.27 | 1.58313 / 59.4 | element 1 |
| 2 | 4.684 | 0.78 | air | asphere |
| 3 | 7.251 | 2.28 | 1.883 / 40.8 | element 2 |
| 4 | 51.396 | 2.27 | air |  |
| 5 | infinity | 2.22 | air | stop |
| 6 | infinity | 0.68 | air |  |
| 7 | -4.991 | 0.7 | 1.92286 / 18.9 | element 3 |
| 8 | -14.303 | 3.08 | 1.7725 / 49.6 | element 4 |
| 9 | -5.84 | 0.13 | air |  |
| 10 | 11.084 | 2.65 | 1.6935 / 53.2 | element 5 |
| 11 | -138.751 | 2.53 | air | asphere |
| 12 | infinity | 2.8 | 1.51633 / 64.1 | element 6 |
| 13 | infinity | 5.881989 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.43185 | -1.1914E-04 | 2.0002E-05 | -2.1183E-06 | 7.5014E-08 |
| 11 | -225.62 | 2.9035E-04 | -6.129E-07 | 1.8758E-09 | -3.0797E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | Fifth Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 5 and 6 are a stop and a stop against stray light; the text does not say which comes
  first. Surface 5 is taken as the aperture stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

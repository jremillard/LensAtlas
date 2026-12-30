# Camera lens, 6 elements, 10 mm, f/2.88

- lens: US6865031B2/embodiment-4
- source: US6865031B2
- example: Fourth Numerical Embodiment in text.md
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
| 1 | 9.774 | 1.27 | 1.58313 / 59.4 | element 1 |
| 2 | 4.237 | 0.72 | air | asphere |
| 3 | 6.031 | 2.38 | 1.883 / 40.8 | element 2 |
| 4 | 17.869 | 2.38 | air |  |
| 5 | infinity | 1.01 | air | stop |
| 6 | infinity | 0.68 | air |  |
| 7 | -4.673 | 0.7 | 1.92286 / 18.9 | element 3 |
| 8 | -23.842 | 3.02 | 1.883 / 40.8 | element 4 |
| 9 | -6.165 | 0.13 | air |  |
| 10 | 11.685 | 2.75 | 1.7433 / 49.3 | element 5 |
| 11 | -60.196 | 2.54 | air | asphere |
| 12 | infinity | 2.8 | 1.51633 / 64.1 | element 6 |
| 13 | infinity | 4.418023 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.37226 | -1.4252E-04 | 1.9507E-05 | -2.1007E-06 | 7.4254E-08 |
| 11 | -225.57 | 1.8293E-04 | -2.6743E-08 | -1.5786E-09 | -6.9053E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | Fourth Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 5 and 6 are a stop and a stop against stray light; the text does not say which comes
  first. Surface 5 is taken as the aperture stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

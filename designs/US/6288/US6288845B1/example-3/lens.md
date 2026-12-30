# Telephoto lens, 9 elements, 293.3711 mm, f/2.9

- lens: US6288845B1/example-3
- source: US6288845B1
- example: Numerical Example 3 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.3711
- f_number: 2.9
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Photographic optical system and
photographing apparatus having the same". It has 9 elements with spherical surfaces only. The focal
length is 293.3711 mm at f/2.9, with a half field of 4.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5000 | 6 | 1.51633 / 64.2 | element 1 |
| 2 | 5000 | 1 | air |  |
| 3 | 131.223 | 15.5 | 1.43387 / 95.1 | element 2 |
| 4 | -456.958 | 0.69 | air |  |
| 5 | 109.758 | 18.23 | 1.497 / 81.6 | element 3 |
| 6 | -503.471 | 3.45 | air |  |
| 7 | -366.505 | 5.55 | 1.72047 / 34.7 | element 4 |
| 8 | 272.539 | 31.3 | air |  |
| 9 | 46.737 | 6.1 | 1.58913 / 61.2 | element 5 |
| 10 | 41.176 | 17.08 | air |  |
| 11 | -209.801 | 6 | 1.80518 / 25.4 | element 6 |
| 12 | -72.597 | 2.5 | 1.6134 / 43.8 | element 7 |
| 13 | 84.88 | 33.2 | air |  |
| 14 | 166.488 | 2.5 | 1.713 / 53.9 | element 8 |
| 15 | 56.556 | 8 | 1.618 / 63.4 | element 9 |
| 16 | -276.571 | 3 | air |  |
| 17 | infinity | 112.2039 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.37112 | mm | 0.002 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are a protective glass with a weak curvature. It throws the reflected light out
  of the picture.
- Radius 1 is printed as 50000.000. It is taken as 5000.000, the same as radius 2: only so does the
  focal length follow (to seven digits; 3 % off as printed). The other two examples have two equal
  radii as well.
- The table was read by an AI from the text of the patent and traced before it was taken.

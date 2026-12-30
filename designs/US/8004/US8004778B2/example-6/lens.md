# Binocular objective, resin lenses, 108 mm, f/4.3, diffractive

- lens: US8004778B2/example-6
- source: US8004778B2
- example: Example 6, table 7, in text.md
- type: telescope objective
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 108
- f_number: 4.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

The objective of a pair of binoculars by Nikon Vision from the patent "Achromatic lens system and
optical apparatus". Two cemented resin lenses are light, and grooves between two layers of resin
correct the color errors. The two prisms that turn the picture upright are drawn unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.4353 | 5 | 1.524440 / 56.21 | element 1 |
| 2 | -100 | 0.4 | 1.527600 / 34.71 | resin layer |
| 3 | -100 | 0.4 | 1.556900 / 50.17 | diffractive |
| 4 | -100 | 2 | 1.582760 / 30.33 | element 4 |
| 5 | 1496.9158 | 47 | air | asphere |
| 6 | infinity | 30 | 1.568829 / 56.05 | prism block, drawn unfolded |
| 7 | infinity | 1.4 | air |  |
| 8 | infinity | 26 | 1.568829 / 56.05 | prism block, drawn unfolded |
| 9 | infinity | 18.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 5 | 0 | 1.56506E-07 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | -9.81658E-05 | 1.73327E-07 | 3E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 108 | mm | 0.432 | printed | lens table of Example 6, table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the grooves as a layer without thickness and with the index 10001. Here they are
  one diffractive surface. The path added is 10000 times the difference of the shapes of the two
  faces of that layer. The printed focal length and image distance follow.
- The field is not printed. The lens was checked near the axis only.
- The table was read by an AI from the text of the patent and traced before it was taken.

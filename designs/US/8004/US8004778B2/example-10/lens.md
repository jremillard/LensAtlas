# Binocular objective, resin lenses, 108 mm, f/4.3, diffractive

- lens: US8004778B2/example-10
- source: US8004778B2
- example: Example 10, table 11, in text.md
- type: telescope objective
- elements: 7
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
| 1 | 56.896 | 5 | 1.524440 / 56.21 | element 1 |
| 2 | -50.0456 | 2 | 1.582760 / 30.33 | element 2 |
| 3 | -233.9456 | 0.4 | 1.527600 / 34.71 | resin layer |
| 4 | -233.9456 | 0.4 | 1.556900 / 50.17 | diffractive |
| 5 | -233.9456 | 25.3 | air | asphere |
| 6 | infinity | 2 | 1.516800 / 64.17 | element 5 |
| 7 | 275.3115 | 17.3 | air |  |
| 8 | infinity | 30 | 1.568829 / 56.05 | prism block, drawn unfolded |
| 9 | infinity | 1.4 | air |  |
| 10 | infinity | 26 | 1.568829 / 56.05 | prism block, drawn unfolded |
| 11 | infinity | 18.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 5 | 0 | 2.0849E-07 |

| surface | C2 | C4 |
|---|---|---|
| 4 | -3.061184E-05 | 5.43278E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 108 | mm | 0.432 | printed | lens table of Example 10, table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the grooves as a layer without thickness and with the index 10001. Here they are
  one diffractive surface. The path added is 10000 times the difference of the shapes of the two
  faces of that layer. The printed focal length and image distance follow.
- The field is not printed. The lens was checked near the axis only.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Ultraviolet warning lens with filter crystals, 120 degrees, f/0.568

- lens: US5504618A/table-1
- source: US5504618A
- example: Table 1 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.193
- f_number: 0.568
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast lens that looks at a field of 120 degrees in the ultraviolet, where the sky is dark. One
of its lenses is a crystal of nickel sulfate, and dyed plastic and colored glass between the lenses
block the remaining light. It is not meant to be sharp: the spot is 9 to 18 degrees wide and shows
only the direction of a target.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.263 | 3.048 | 1.4584 | element 1 |
| 2 | 27.9908 | 28.5496 | air |  |
| 3 | -975.36 | 37.338 | 1.4584 | element 2 |
| 4 | -44.831 | 0.508 | air |  |
| 5 | infinity | 0.1016 | 1.48 | plate |
| 6 | infinity | 7.62 | 1.54 | plate |
| 7 | infinity | 0.508 | air |  |
| 8 | 65.151 | 27.305 | 1.4584 | element 3 |
| 9 | -116.586 | 0.508 | air |  |
| 10 | 32.639 | 31.496 | 1.51 | element 4 |
| 11 | infinity | 0.254 | 1.3 | plate |
| 12 | infinity | 5.0038 | 1.4584 | plate |
| 13 | infinity | 8.301597 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.193 | mm | 2.9 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is printed in inches; all lengths here are multiplied by 25.4.
- The printed indexes are those of the yellow d line. With them the focal length is 22.72 mm; the
  printed value `f` belongs to the ultraviolet. With the index of fused silica at 0.274 micrometers
  (1.496), of sapphire (1.834), an index of 1.566 for nickel sulfate and the other materials raised
  in proportion, all four lenses of the patent reach their printed focal lengths within 0.06 %. This
  proves the table; the wavelength is not printed.
- The aperture is the printed ratio of the focal length to the width of the light bundle.
- The table was read by an AI from the text of the patent and traced before it was taken.

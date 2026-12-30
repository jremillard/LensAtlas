# Reproduction lens, 7 elements, 43 mm, f/3.5

- lens: US5040884A/embodiment-9
- source: US5040884A
- example: Embodiment 9 in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 43
- f_number: 3.5
- half_field_deg: 19.4
- magnification: -0.112
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Reading lens system for use in scanner".
It has 7 elements with spherical surfaces only. The focal length is 43 mm at f/3.5, with a half
field of 19.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 405.2894 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image
  of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.606 | 6.786 | 1.816 / 46.62 | element 1 |
| 2 | 58.666 | 1.619 | 1.84666 / 23.89 | element 2 |
| 3 | 27.485 | 0.703 | air |  |
| 4 | 11.218 | 1.282 | 1.84666 / 23.89 | element 3 |
| 5 | 8.844 | 4.088 | air |  |
| 6 | infinity | 5.933 | air | stop |
| 7 | -7.887 | 1.875 | 1.84666 / 23.89 | element 4 |
| 8 | -10.152 | 0.5 | air |  |
| 9 | -58.509 | 2.113 | 1.84666 / 23.89 | element 5 |
| 10 | 1775.017 | 5.442 | 1.816 / 46.62 | element 6 |
| 11 | -19.061 | 28.277 | air |  |
| 12 | infinity | 0.7 | 1.51633 / 64.15 | element 7 |
| 13 | infinity | 1.172188 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | Embodiment 9 in text.md |
| f12 | focal length of the cemented first component | surfaces 1 to 3 | 38.496 | mm | 0.08 | printed | f/f12 = 1.117 of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification -0.112. The last thickness is the
  paraxial image of that object.
- The table prints the number 12 for the last two surfaces. The second one is surface 13, the rear
  of the cover plate.
- The table was read by an AI from the text of the patent and traced before it was taken.

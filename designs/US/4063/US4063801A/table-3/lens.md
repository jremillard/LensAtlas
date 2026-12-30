# Telephoto lens, 6 elements, 250.8 to 276.06 mm, f/3.5

- lens: US4063801A/table-3
- source: US4063801A
- example: Table 3 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 250.8 to 276.06
- f_number: 3.5
- half_field_deg: 2.2
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon that focuses inside: the front group stands still and the two rear members
move by different amounts, so that the light does not change its corrections near the lens. It has 6
elements. The focal length is 276.06 mm at f/3.5, and 250.8 mm at the setting for 5 m.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | d6 | d8 | d11 |
|---|---|---|---|---|---|
| 1 | 276.06 | infinity | 59.72 | 1.17 | 108.6016 |
| 2 | 250.8 | 4730.88 | 61.72 | 7.3 | 100.4684 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 184.499 | 11.16 | 1.618 / 63.4 | element 1 |
| 2 | -201.838 | 23.15 | air |  |
| 3 | -114.3 | 5.2 | 1.73 / 31.4 | element 2 |
| 4 | 3543.068 | 46.49 | air |  |
| 5 | 182.695 | 7.88 | 1.618 / 63.4 | element 3 |
| 6 | -229.238 | d6 | air |  |
| 7 | 69.773 | 1.72 | 1.72342 / 50 | element 4 |
| 8 | 86.229 | d8 | air |  |
| 9 | 84.282 | 3 | 1.735 / 42.7 | element 5 |
| 10 | -319.319 | 1 | 1.6935 / 53.3 | element 6 |
| 11 | 41.236 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 276.06 | mm | 1.1 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 250.8 | mm | 1 | printed | Table 3 in text.md |
| image | paraxial focus from the last surface | position 1 | 108.6 | mm | 0.3 | printed | Table 3 in text.md |
| image_near | paraxial image distance from the last surface | position 2 | 100.5 | mm | 0.3 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The second position is the setting for an object 5 m from the image plane (the text says "a
  distance of 5 meters measured from the image plane"). The object distance in the table is counted
  from surface 1. The printed image distances of both settings follow to a hundredth of a mm or a
  few.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Telephoto lens, 7 elements, 251.4 to 278.6 mm, f/3.5

- lens: US4063801A/table-1
- source: US4063801A
- example: Table 1 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 251.4 to 278.6
- f_number: 3.5
- half_field_deg: 2.2
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon that focuses inside: the front group stands still and the two rear members
move by different amounts, so that the light does not change its corrections near the lens. It has 7
elements. The focal length is 278.6 mm at f/3.5, and 251.4 mm at the setting for 5 m.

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

| position | focal length | object distance | d6 | d9 | d12 |
|---|---|---|---|---|---|
| 1 | 278.6 | infinity | 52.56 | 1.22 | 104.9728 |
| 2 | 251.4 | 4730.27 | 54.06 | 6.09 | 98.6093 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 173.019 | 14.05 | 1.618 / 63.4 | element 1 |
| 2 | -202.393 | 23.17 | air |  |
| 3 | -114.403 | 5.2 | 1.73 / 31.2 | element 2 |
| 4 | 3480.006 | 51.78 | air |  |
| 5 | 183.248 | 7.78 | 1.618 / 63.4 | element 3 |
| 6 | -231.576 | d6 | air |  |
| 7 | 65.632 | 4 | 1.7 / 55.2 | element 4 |
| 8 | 595.39 | 1 | 1.65 / 33.4 | element 5 |
| 9 | 84.857 | d9 | air |  |
| 10 | 100.459 | 3 | 1.735 / 33 | element 6 |
| 11 | -176.924 | 1 | 1.6935 / 53.3 | element 7 |
| 12 | 39.579 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 278.6 | mm | 1.11 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 251.4 | mm | 1.01 | printed | Table 1 in text.md |
| image | paraxial focus from the last surface | position 1 | 104.98 | mm | 0.3 | printed | Table 1 in text.md |
| image_near | paraxial image distance from the last surface | position 2 | 98.6 | mm | 0.3 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The second position is the setting for an object 5 m from the image plane (the text says "a
  distance of 5 meters measured from the image plane"). The object distance in the table is counted
  from surface 1. The printed image distances of both settings follow to a hundredth of a mm or a
  few.
- The table was read by an AI from the text of the patent and traced before it was taken.

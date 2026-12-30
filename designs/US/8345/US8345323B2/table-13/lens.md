# Document scanner lens, 5 elements, 46.87 mm, f/4.5

- lens: US8345323B2/table-13
- source: US8345323B2
- example: Table 13, TABLE-US-00013 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 46.87
- f_number: 4.5
- half_field_deg: 18.15
- wavelength_um: 0.5461
- reading: program

## Description

A document scanner lens by FUJIFILM Corporation from the patent "Image reading lens system and image
reading apparatus". It has 5 elements. The focal length is 46.87 mm at f/4.5, with a half field of
18.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at the e line (546.1 nm), the Abbe number at the d line.

## System

- Object at a distance of 480.96 from surface 1.
- Stop: not given. Use surface 4. No expected value depends on it.
- F-number 4.5 (focal length divided by entrance pupil diameter).
- Half field: 18.15 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.585 | 6.09 | 1.62033 / 63.4 | element 1 |
| 2 | 51.185 | 0.94 | air |  |
| 3 | -41.950 | 2.88 | 1.63003 / 35.7 | element 2 |
| 4 | 19.498 | 1.29 | air |  |
| 5 | 19.233 | 8.55 | 1.71615 / 53.9 | element 3 |
| 6 | -71.443 | 0.72 | air |  |
| 7 | 113.978 | 7.8 | 1.83932 / 37.2 | element 4 |
| 8 | -68.847 | 5.38 | air |  |
| 9 | -11.765 | 6.64 | 1.65222 / 33.8 | element 5 |
| 10 | -33.713 | 21.7449 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.87 | mm | 0.187 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the imaging magnification 0.11 and no distances. The object distance and the
  last thickness are calculated from it. The picture is then sharp over the whole field.
- The patent does not say where the aperture stop is. With surface 4, near the middle of the lens,
  the picture is sharp over the whole field.

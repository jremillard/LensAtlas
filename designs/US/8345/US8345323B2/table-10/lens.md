# Document scanner lens, 5 elements, 43.4 mm, f/4.5

- lens: US8345323B2/table-10
- source: US8345323B2
- example: Table 10, TABLE-US-00010 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 43.4
- f_number: 4.5
- half_field_deg: 19.75
- wavelength_um: 0.5461
- reading: program

## Description

A document scanner lens by FUJIFILM Corporation from the patent "Image reading lens system and image
reading apparatus". It has 5 elements. The focal length is 43.4 mm at f/4.5, with a half field of
19.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at the e line (546.1 nm), the Abbe number at the d line.

## System

- Object at a distance of 445.68 from surface 1.
- Stop: not given. Use surface 4. No expected value depends on it.
- F-number 4.5 (focal length divided by entrance pupil diameter).
- Half field: 19.75 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.458 | 5.87 | 1.62033 / 63.4 | element 1 |
| 2 | 48.007 | 0.88 | air |  |
| 3 | -39.847 | 2.66 | 1.63003 / 35.7 | element 2 |
| 4 | 18.292 | 1.18 | air |  |
| 5 | 17.869 | 8.28 | 1.71615 / 53.9 | element 3 |
| 6 | -82.942 | 0.38 | air |  |
| 7 | 96.049 | 7.21 | 1.83932 / 37.2 | element 4 |
| 8 | -60.441 | 5.16 | air |  |
| 9 | -10.923 | 6.02 | 1.65222 / 33.8 | element 5 |
| 10 | -30.927 | 19.9818 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43.4 | mm | 0.174 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the imaging magnification 0.11 and no distances. The object distance and the
  last thickness are calculated from it. The picture is then sharp over the whole field.
- The patent does not say where the aperture stop is. With surface 4, near the middle of the lens,
  the picture is sharp over the whole field.

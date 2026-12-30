# Copying lens, 6 elements, 99.832 to 100.03 mm, f/3.2

- lens: US4319810A/embodiment-3
- source: US4319810A
- example: Third Embodiment in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 99.832 to 100.03
- f_number: 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A four-group copying lens by Nippon Kogaku, nearly symmetric about the diaphragm. The spaces before
the second and behind the third group change with the magnification, which keeps the coma small. The
focal length is 100 mm at f/3.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: between surfaces 5 and 6, in the middle of the space. The text puts the diaphragm between
  the second and the third group.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | d3 | d7 | d10 |
|---|---|---|---|---|---|---|
| 1 | 100.03 | -0.02 | 5068.14883 | 1.934 | 1.91 | 74.78789 |
| 2 | 100 | -0.1 | 1066.60839 | 2.058 | 1.786 | 82.98776 |
| 3 | 99.911 | -0.5 | 265.50386 | 2.554 | 1.29 | 123.7426 |
| 4 | 99.832 | -1 | 164.75957 | 2.976 | 0.868 | 174.2993 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.08 | 12.647 | 1.744 / 44.9 | element 1 |
| 2 | 409.165 | 2.48 | 1.64831 / 33.8 | element 2 |
| 3 | 20.037 | d3 | air |  |
| 4 | 31.692 | 4.464 | 1.66446 / 35.9 | element 3 |
| 5 | 49.596 | 9.175 | air |  |
| 6 | -91.256 | 4.464 | 1.62041 / 60.3 | element 4 |
| 7 | -36.403 | d7 | air |  |
| 8 | -23.93 | 5.704 | 1.64831 / 33.8 | element 5 |
| 9 | -136.388 | 13.887 | 1.717 / 47.9 | element 6 |
| 10 | -33.428 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_design | focal length | position 2 | 100 | mm | 0.4 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the text the indices n5 and n6 stand one line too high, beside r7 and r8. They belong to the
  lenses behind r8 and r9; with them the focal length is 100.0 as printed.
- The focal lengths of the positions are calculated; the patent prints 100 for the lens.
- The object distances are calculated from the printed magnifications.
- The table was read by an AI from the text of the patent and traced before it was taken.

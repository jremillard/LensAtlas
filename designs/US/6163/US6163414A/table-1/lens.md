# Scanner lens, 6 elements, 79.326 mm, f/4

- lens: US6163414A/table-1
- source: US6163414A
- example: Table 1 in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 79.326
- f_number: 4
- half_field_deg: 19.07
- magnification: -0.2204
- wavelength_um: 0.5876
- reading: AI

## Description

A scanner lens by Fuji Xerox Co., Ltd. from the patent "Image reading apparatus". It has 6 elements
with spherical surfaces only. The focal length is 79.326 mm at f/4, with a half field of 19.07
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 402.1 from surface 1.
- Stop: 11.18 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.07 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.55 | 5.77 | 1.639 / 55.5 | element 1 |
| 2 | 79.76 | 0.1 | air |  |
| 3 | 24.32 | 7.19 | 1.639 / 55.5 | element 2 |
| 4 | 51.57 | 0.95 | 1.648 / 33.8 | element 3 |
| 5 | 16.55 | 22.36 | air |  |
| 6 | -16.1 | 0.95 | 1.603 / 38 | element 4 |
| 7 | -104.8 | 6.65 | 1.639 / 55.5 | element 5 |
| 8 | -22.7 | 0.16 | air |  |
| 9 | -165 | 5.47 | 1.639 / 55.5 | element 6 |
| 10 | -37.25 | 65.93339 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at the given distance | -0.2204 |  | 0.001 | printed | pixel size and resolution in text.md, see the notes |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Half field: the patent names 19.07 degrees as the field angle near the end of the original.
- The patent prints neither the focal length (79.3 here) nor the object distance. The magnification
  comes from two printed numbers: 600 pixels per inch on the original and pixels of 9.33 micrometres
  (the text has "0.933 mm", a misprint). The object distance was chosen to give it, so this number
  does not check the table. What speaks for the table: the light is sharp over the whole field, and
  tables 1 and 2 give the same focal length within 0.1 %.
- The stop is a rectangular opening, 12.2 high in the scanning direction, between surfaces 5 and 6.
  Its exact place is not printed.
- Claim 9 prints the same lens with d9 = 4.47 and an Abbe number of 47.5 for the last lens. The
  table has 5.47 and 55.5. The table is kept. Both forms are about equally sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.

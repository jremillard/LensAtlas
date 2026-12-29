# Lithography lens, 1:1, 100 mm

- lens: US5103342A/embodiment-4
- source: US5103342A
- example: Embodiment 4, Table 7A, in text.md
- type: lithography, lenses
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: 9.5
- magnification: -1
- wavelength_um: 0.5876
- reading: program

## Description

A lens by Dainippon Screen that copies the pattern of a mask onto a wafer, at the same size. One
plane plate in the middle is swapped: with a cemented pair of glasses the lens is sharp in the light
that is used to line up the mask, with a single plate in the light of the exposure. The table has
the cemented pair (first structure).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 176.491 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.64523 | 5.233135 | 1.62041 / 60.3 | element 1 |
| 2 | -163.92645 | 2.636136 | air |  |
| 3 | -79.94418 | 2.93945 | 1.52944 / 51.7 | element 2 |
| 4 | 19.50754 | 2.78028 | air |  |
| 5 | 32.21472 | 1.466666 | 1.51633 / 64.1 | element 3 |
| 6 | 18.4108 | 0.388155 | air |  |
| 7 | 18.17208 | 3.192347 | 1.497 / 81.6 | element 4 |
| 8 | 71.37663 | 3.779585 | air |  |
| 9 | infinity | 2 | 1.58921 / 41.1 | element 5 |
| 10 | -446.01349 | 1.333333 | 1.58913 / 61.2 | element 6 |
| 11 | infinity | 0.399439 | air |  |
| 12 | -88.65313 | 2.713863 | 1.497 / 81.6 | element 7 |
| 13 | -19.13591 | 0.453135 | air |  |
| 14 | -19.56262 | 1.466666 | 1.51633 / 64.1 | element 8 |
| 15 | -35.45453 | 2.305831 | air |  |
| 16 | -19.39756 | 2.273398 | 1.52944 / 51.7 | element 9 |
| 17 | 74.96778 | 2.634602 | air |  |
| 18 | 156.28138 | 5.036366 | 1.62041 / 60.3 | element 10 |
| 19 | -25.61406 | 176.682 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 7A in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification 1, like the distance of the image. The
  patent prints it without a sign; the image is real, so it is upside down.
- The second structure (Table 7B) has a plane plate of one glass instead of the cemented pair and is
  the same for the d line otherwise.

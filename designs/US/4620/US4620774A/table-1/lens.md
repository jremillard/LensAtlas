# Telephoto lens, 8 elements, 174.79 to 200.005 mm, f/3.5

- lens: US4620774A/table-1
- source: US4620774A
- example: TABLE I in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 174.79 to 200.005
- f_number: 3.5
- magnification: 0 and -0.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Vivitar Corporation from the patent "Internal focusing lens". It has 8 elements
with spherical surfaces only. The focal length is 174.79 to 200.005 mm at f/3.5. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d5 | d8 | d16 |
|---|---|---|---|---|---|---|
| 1 | 200.005 | infinity | 3.5 | 26.24 | 14.69 | 62.94933 |
| 2 | 174.79 | 2049.8 | not given | 16.3 | 24.63 | 62.94908 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.536 | 3 | 1.755 / 27.5 | element 1 |
| 2 | 55.627 | 9.3 | 1.518 / 59 | element 2 |
| 3 | -1716.968 | 0.2 | air |  |
| 4 | 61.093 | 6.2 | 1.518 / 59 | element 3 |
| 5 | 166.627 | d5 | air |  |
| 6 | 95.862 | 5.7 | 1.518 / 59 | element 4 |
| 7 | -372.234 | 2.5 | 1.755 / 27.5 | element 5 |
| 8 | 459.365 | d8 | air |  |
| 9 | infinity | 1.3 | air | stop |
| 10 | -1706.445 | 2.5 | 1.743 / 49.2 | element 6 |
| 11 | 34.251 | 2.56 | air |  |
| 12 | -138.575 | 2 | 1.658 / 57.3 | element 7 |
| 13 | 15.561 | 8 | 1.667 / 48.3 | element 8 |
| 14 | -62.828 | 2.8 | air |  |
| 15 | infinity | 20 | 1.517 / 62.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200.005 | mm | 0.8 | printed | TABLE I in text.md |
| m_near | magnification | position 2 | -0.1 |  | 0.02 | printed | TABLE I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the two focusing spaces for far objects and for the magnification -0.1. The
  object distance of position 2 is not printed; it is calculated so that the film stays in its
  place, and gives a magnification of -0.0987.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Telephoto lens, 8 elements, 174.05 to 200.19 mm, f/3.5

- lens: US4620774A/table-5
- source: US4620774A
- example: TABLE V in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 174.05 to 200.19
- f_number: 3.5
- magnification: 0 and -0.1
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Vivitar Corporation from the patent "Internal focusing lens". It has 8 elements
with spherical surfaces only. The focal length is 174.05 to 200.19 mm at f/3.5. The table gives 2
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
| 1 | 200.19 | infinity | 3.5 | 29.88 | 8.68 | 60.36414 |
| 2 | 174.05 | 2047.4 | not given | 19.89 | 18.67 | 60.36439 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81 | 8 | 1.487 / 70.4 | element 1 |
| 2 | -1999.8 | 0.2 | air |  |
| 3 | 70 | 9 | 1.487 / 70.4 | element 2 |
| 4 | -473.01 | 3 | 1.728 / 28.3 | element 3 |
| 5 | 172.76 | d5 | air |  |
| 6 | 91.05 | 7 | 1.62 / 60.3 | element 4 |
| 7 | -154 | 2.5 | 1.806 / 40.7 | element 5 |
| 8 | 373.2 | d8 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | -400 | 2.5 | 1.72 / 50.3 | element 6 |
| 11 | 36 | 2.67 | air |  |
| 12 | -1474.7 | 2 | 1.62 / 60.3 | element 7 |
| 13 | 15.18 | 8 | 1.624 / 47.1 | element 8 |
| 14 | -93 | 3.5 | air |  |
| 15 | infinity | 16.215 | 1.517 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200.19 | mm | 0.801 | printed | TABLE V in text.md |
| m_near | magnification | position 2 | -0.1 |  | 0.02 | printed | TABLE V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the two focusing spaces for far objects and for the magnification -0.1. The
  object distance of position 2 is not printed; it is calculated so that the film stays in its
  place, and gives a magnification of -0.0992.
- The table was read by an AI from the text of the patent and traced before it was taken.

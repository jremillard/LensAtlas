# Copying lens that zooms with gas pressure, 6 elements, set to 0.633x

- lens: US4758072A/magnification-0-633x
- source: US4758072A
- example: Table, setting 0.633x in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 177.61
- magnification: -0.633
- wavelength_um: 0.5876
- reading: AI

## Description

A very unusual zoom lens by Xerox for a copier, from the patent "Gas zoom lens assembly". Nothing
moves inside the lens. The chambers between its glass elements are filled with a heavy gas, and
pistons change the pressure. The refractive index of the gas then goes from 1.000 to 1.0075, and the
focal length changes by 5 percent. The lens as a whole is moved to a new place for the other
magnification.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 389.544 from surface 1.
- Stop: surface 6.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.326 | 10.763 | 1.62041 / 60.3 | element 1 |
| 2 | 110.73 | 8.37 | 1 | gas |
| 3 | 49.551 | 7.271 | 1.62041 / 60.3 | element 2 |
| 4 | 108.785 | 4.385 | 1.59551 / 39.2 | element 3 |
| 5 | 33.266 | 19.338 | 1.0075 | gas |
| 6 | infinity | 19.338 | 1.0075 | stop |
| 7 | -33.266 | 4.385 | 1.59551 / 39.2 | element 4 |
| 8 | -108.785 | 7.271 | 1.62041 / 60.3 | element 5 |
| 9 | -49.551 | 8.37 | 1 | gas |
| 10 | -110.73 | 10.763 | 1.62041 / 60.3 | element 6 |
| 11 | -52.326 | 221.422 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 221.422 | mm | 0.3 | printed | Table, setting 0.633x in text.md |
| magnification | lateral magnification |  | -0.633 |  | 0.004 | printed | text, paragraph (27) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces between the lenses are filled with a heavy gas. The rows with an index near 1 are the
  gas. In this setting the outer chambers have 1 and the middle one 1.0075.
- The focal length is 177.61 mm from the table; the patent does not print it. With the printed
  object distance the image falls 221.47 mm behind the lens, printed is 221.422 mm.
- The indices of the gas are also given only as "1.0075 to 1.000"; the text tells which chamber has
  which value at which magnification.
- The other setting of the same lens is in the folder beside this one.
- The table was read by an AI from the text of the patent and traced before it was taken.

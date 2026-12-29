# Telecentric laser scanning lens, 100 mm F/20, example 3

- lens: US4925279A/example-3
- source: US4925279A
- example: Example 3, Tables 5 and 6, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 20
- wavelength_um: 0.6328
- reading: AI

## Description

An f-theta lens for a laser printer, by Dainippon Screen. It is telecentric: the beam hits the paper
at a right angle all along the line, so the line keeps its length when the paper is not quite flat.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15 | air | stop: scanning mirror |
| 2 | -49.574 | 2.7 | 1.78472/25.7 |  |
| 3 | -23.68 | 3.4 | air |  |
| 4 | -17.325 | 1 | 1.51633/64.1 |  |
| 5 | 245.713 | 14.13 | air |  |
| 6 | -54.458 | 3.1 | 1.78472/25.7 |  |
| 7 | -49.97 | 0.5 | air |  |
| 8 | -159.298 | 9 | 1.78472/25.7 |  |
| 9 | -38.543 | 116 | air |  |
| 10 | infinity | 9.5 | 1.51633/64.1 |  |
| 11 | -176.901 | 7.321002 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | with the index at 632.8 nm | 100 | mm | 1.5 | printed | table |
| f_5 | focal length of the fifth lens | surfaces 10 to 11, with the index at 632.8 nm | 343.8 | mm | 1.5 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed indices are those of the yellow d line (587.6 nm). With them the focal length is
  98.78. With the indices of the same glasses at the 632.8 nm of the laser (1.77862 for 1.78472,
  1.51462 for 1.51633, 1.71230 for 1.71736) it is 100.0 as printed, and that of the fifth lens is as
  printed too.
- Wavelength: Tables 2, 4, 6 and 8 print "623.8 mm"; the text says 632.8 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.

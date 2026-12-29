# Telecentric laser scanning lens, 100 mm F/20, example 4

- lens: US4925279A/example-4
- source: US4925279A
- example: Example 4, Tables 7 and 8, in text.md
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
| 2 | -40.018 | 2 | 1.71736/29.5 |  |
| 3 | -30.385 | 11.33 | air |  |
| 4 | -20.391 | 1 | 1.78472/25.7 |  |
| 5 | -112.974 | 2.46 | air |  |
| 6 | -35.1 | 4.2 | 1.71736/29.5 |  |
| 7 | -28.594 | 3.7 | air |  |
| 8 | -102.502 | 9.5 | 1.71736/29.5 |  |
| 9 | -35.179 | 40 | air |  |
| 10 | infinity | 14.5 | 1.51633/64.1 |  |
| 11 | -83.148 | 119.4861 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | with the index at 632.8 nm | 100 | mm | 1.5 | printed | table |
| f_5 | focal length of the fifth lens | surfaces 10 to 11, with the index at 632.8 nm | 161.6 | mm | 1.5 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed indices are those of the yellow d line (587.6 nm). With them the focal length is
  99.37. With the indices of the same glasses at the 632.8 nm of the laser (1.77862 for 1.78472,
  1.51462 for 1.51633, 1.71230 for 1.71736) it is 100.0 as printed, and that of the fifth lens is as
  printed too.
- Misprint: the patent prints -38.179 for the radius of surface 9 (r_8). With it the focal length is
  117.2 and not 100. With -35.179 it is 100.04, and the beams leave the lens at the same small
  angles as in the other three examples.
- Wavelength: Tables 2, 4, 6 and 8 print "623.8 mm"; the text says 632.8 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Laser scanning lens, 5 elements, 1 mm, f/3

- lens: US4527858A/embodiment-4
- source: US4527858A
- example: Embodiment 4, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- half_field_deg: not given
- wavelength_um: 0.6327999999999999
- reading: program

## Description

A laser scanning lens by Canon Kabushiki Kaisha from the patent "Uniform speed scanning lens having
a high resolving power". It has 5 elements with spherical surfaces only. The focal length is 1 mm at
f/3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 632.8 nm.

## System

- Object at infinity.
- Stop: 0.9439 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.4188 | 0.1666 | 1.8001 | element 1 |
| 2 | -0.5792 | 0.0927 | air |  |
| 3 | -1.772 | 0.2236 | 1.65 | element 2 |
| 4 | -0.9345 | 0.0132 | air |  |
| 5 | -6.2893 | 0.1324 | 1.7608 | element 3 |
| 6 | -2.6786 | 0.0084 | air |  |
| 7 | 1.0716 | 0.8974 | 1.609 | element 4 |
| 8 | -4.5984 | 0.3281 | air |  |
| 9 | -0.9357 | 0.0246 | 1.8 | element 5 |
| 10 | -13.8821 | 0.254311 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.2545 | mm | 0.0015 | printed | lens table |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

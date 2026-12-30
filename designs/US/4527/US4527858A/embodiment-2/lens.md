# Laser scanning lens, 5 elements, 1 mm, f/3

- lens: US4527858A/embodiment-2
- source: US4527858A
- example: Embodiment 2, in text.md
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
- Stop: 1.1028 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.4212 | 0.1745 | 1.8 | element 1 |
| 2 | -0.5391 | 0.0049 | air |  |
| 3 | 2.6147 | 0.2404 | 1.6726 | element 2 |
| 4 | -3.0344 | 0.014 | air |  |
| 5 | 1.8431 | 0.4447 | 1.7292 | element 3 |
| 6 | -18.8206 | 0.1486 | air |  |
| 7 | 3.0407 | 0.3513 | 1.8 | element 4 |
| 8 | -9.1538 | 0.307 | air |  |
| 9 | -0.7904 | 0.01939 | 1.5306 | element 5 |
| 10 | 3.8326 | 0.20221 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.2022 | mm | 0.0015 | printed | lens table |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

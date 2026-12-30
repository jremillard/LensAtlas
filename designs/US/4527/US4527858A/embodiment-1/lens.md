# Laser scanning lens, 4 elements, 1 mm, f/3

- lens: US4527858A/embodiment-1
- source: US4527858A
- example: Embodiment 1, in text.md
- type: laser scanning lens
- elements: 4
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
a high resolving power". It has 4 elements with spherical surfaces only. The focal length is 1 mm at
f/3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 632.8 nm.

## System

- Object at infinity.
- Stop: 0.9996 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.3712 | 0.1795 | 1.6983 | element 1 |
| 2 | -0.4997 | 0.0344 | air |  |
| 3 | 27.0356 | 0.4268 | 1.6881 | element 2 |
| 4 | -1.2229 | 0.0278 | air |  |
| 5 | 0.9968 | 0.5241 | 1.5706 | element 3 |
| 6 | -6.702 | 0.3715 | air |  |
| 7 | -0.9242 | 0.0395 | 1.7979 | element 4 |
| 8 | 18.1544 | 0.316031 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.3158 | mm | 0.0015 | printed | lens table |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

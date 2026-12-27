# Camera lens, 5 elements, 1 mm, f/6.13

- lens: US8098441B2/embodiment-13
- source: US8098441B2
- example: Numerical Embodiment 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 6.13
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Medical Systems Corp. from the patent "Objective lens for endoscopes". It
has 5 elements with spherical surfaces only. The focal length is 1 mm at f/6.13.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 8.7 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.7278 | 0.497 | 1.88815 / 40.76 | element 1 |
| 2 | 0.7042 | 0.6337 | air |  |
| 3 | 14.9842 | 0.6213 | 1.81078 / 40.88 | element 2 |
| 4 | infinity | 0.0124 | air | stop |
| 5 | infinity | 1.6521 | 1.81078 / 40.88 | element 3 |
| 6 | -1.4337 | 0.0621 | air | conic |
| 7 | 4.6868 | 1.1432 | 1.73234 / 54.68 | element 4 |
| 8 | -1.4911 | 0.3728 | 1.93429 / 18.9 | element 5 |
| 9 | -7.1683 | 0.74 | air |  |
| 10 | infinity | 1.7 | 1.51825 / 64.14 |  |
| 11 | infinity | 0.007412 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 6 | -0.36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.8672 | mm | 0.00747 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.76037). The patent means something else, or the number was misread.

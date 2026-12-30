# Zoom lens, 12 elements, 4.16 to 66.37 mm, f/2 to f/3.1

- lens: US7768714B2/embodiment-1
- source: US7768714B2
- example: Numerical Example of Embodiment 1, without the extender, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.16 to 66.37
- f_number: 2 to 3.1
- half_field_deg: 24.2 to 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens with a wide range by Canon from the patent "Extender lens apparatus and optical
apparatus", for small video cameras. It has 12 elements. In the patent a small extra lens can be
swung into it, which makes the focal length longer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.16 | 2 | 24.2 | 0.46 | 18.8 | 9.04 | 7.578 |
| 2 | 66.37 | 3.1 | 1.6 | 17.65 | 1.61 | 10.78 | 5.848 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.554 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 20.481 | 5 | 1.696797 / 55.5 | element 2 |
| 3 | 509.922 | 0.5 | air |  |
| 4 | 20.65 | 2.8 | 1.772499 / 49.6 | element 3 |
| 5 | 56.456 | d5 | air |  |
| 6 | 39.422 | 0.6 | 1.882997 / 40.8 | element 4 |
| 7 | 5.519 | 3 | air |  |
| 8 | -17.085 | 0.6 | 1.882997 / 40.8 | element 5 |
| 9 | 62.642 | 0.3 | air |  |
| 10 | 9.742 | 3 | 1.84666 / 23.9 | element 6 |
| 11 | -16.25 | 0.2 | air |  |
| 12 | -11.91 | 0.6 | 1.785896 / 44.2 | element 7 |
| 13 | 15.84 | d13 | air |  |
| 14 | 16.357 | 1.8 | 1.74013 / 49.2 | element 8, asphere |
| 15 | 142.777 | 1.5 | air |  |
| 16 | infinity | 2 | air | stop |
| 17 | 35.978 | 0.6 | 1.84666 / 23.9 | element 9 |
| 18 | 10.976 | 2.5 | 1.51633 / 64.1 | element 10 |
| 19 | -17.404 | d19 | air |  |
| 20 | 12.697 | 2.5 | 1.696797 / 55.5 | element 11 |
| 21 | -9.883 | 0.6 | 1.834 / 37.2 | element 12 |
| 22 | -95.156 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 14 | -6.88486 | 5.0733E-03 | 1.112E-04 | -1.801387E-06 | 1.96797E-07 | -1.49004E-08 | 3.32099E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.16 | mm | 0.0166 | printed | lens table of Numerical Example of Embodiment 1, without the extender in text.md |
| f_2 | focal length | position 2 | 66.37 | mm | 0.265 | printed | lens table of Numerical Example of Embodiment 1, without the extender in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms start with A r². With A as the term of r² the printed focal lengths follow
  within 0.1 % at both ends and the light is sharp. With A as the term of r⁴ they are missed by 0.7
  to 1.7 %.
- The lens is given without the extender: the tables with the extender are only pictures in the text
  and could not be read.
- The last space is not printed. It is the calculated paraxial focus at each setting.
- The table was read by an AI from the text of the patent and traced before it was taken.

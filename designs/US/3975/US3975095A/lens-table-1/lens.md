# Projection lens, 4 elements, 24 mm, f/3.5

- lens: US3975095A/lens-table-1
- source: US3975095A
- example: Lens table 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Catoptric projection system with a
spherical reflecting surface". It has 4 elements with spherical surfaces only. The focal length is
24 mm at f/3.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.1 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.154 | 2.34 | 1.691 | element 1 |
| 2 | -126.25 | 1.57 | air |  |
| 3 | -15.889 | 0.71 | 1.61293 | element 2 |
| 4 | 8.933 | 1.65 | air |  |
| 5 | -115.445 | 0.89 | 1.69895 | element 3 |
| 6 | 9.3667 | 3.2 | 1.8061 | element 4 |
| 7 | -13.616 | 19.390086 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In use the lens stands 330 in front of a convex mirror with a radius of 660, turned by 35 degrees;
  the magnification is then 22.9 (18.8 with a plane mirror). The mirror and the cylindrical lens in
  front of it (radius 1351.35, thickness 5, index 1.51633) are not in the table here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

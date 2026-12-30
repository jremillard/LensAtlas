# Miniature camera lens, 3 elements, 5.29 mm, f/3.6

- lens: US7486328B2/example-5
- source: US7486328B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.29
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Picture-taking lens, image
pick-up unit and hand-held device". It has 3 elements and 6 aspheric surfaces. The focal length is
5.29 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.2.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.178 | 1.1 | 1.5318 / 56 | element 1, asphere |
| 2 | 8.715 | 0.24 | air | asphere |
| 3 | infinity | 1 | air | stop in the patent, stop |
| 4 | -1.621 | 1.15 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -1.072 | 0.1 | air | 4 in the patent, asphere |
| 6 | -20.849 | 1.37 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | 2.116 | 0.5 | air | 6 in the patent, asphere |
| 8 | infinity | 0.5 | 1.51633 / 64.1 | 7 in the patent |
| 9 | infinity | 0.836771 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.45556 | 2.7941E-03 | 6.3467E-03 | -3.9078E-03 | 1.5145E-03 | -2.3846E-04 |
| 2 | -12.154 | 4.3903E-03 | -6.0293E-03 | 3.8119E-03 | 0 | 0 |
| 4 | 0.7941 | 2.1032E-02 | -6.7442E-02 | 5.5445E-02 | -5.7686E-02 | 4.0773E-02 |
| 5 | -3.0283 | -1.2185E-01 | 6.1158E-02 | -2.7598E-02 | 2.7601E-03 | 1.0413E-03 |
| 6 | 11.544 | -4.9454E-03 | -1.1705E-03 | 1.0029E-03 | -2.6534E-04 | 2.058E-05 |
| 7 | -12.34 | -2.8511E-02 | 4.8343E-03 | -6.4832E-04 | 4.309E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.29 | mm | 0.0212 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.83 | mm | 0.006 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.836771). The
  patent means something else, or the number was misread.
- Field: half of the image diagonal 2Y = 6.4 mm that the table prints.

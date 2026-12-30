# Zoom lens, 7 elements, 23.85 to 67.91 mm, f/4.6 to 10.2

- lens: US6219190B1/example-1
- source: US6219190B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.85 to 67.91
- f_number: 4.6 to 10.2
- half_field_deg: 35.95 to 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces, two of them with a diffractive structure. The focal length is 23.85 to 67.91 mm at f/4.6
to 10.2, with a half field of 35.95 to 14.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.5876 um, first order, so in radians 2π φ / 0.0005876. At another wavelength λ the
  path is φ λ / 0.5876. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 23.85 | 4.6 | 35.95 | 9.34 | 5.873 |
| 2 | 40.16 | not given | not given | 4.24 | 21.9811 |
| 3 | 67.91 | 10.2 | 14.3 | 1.2 | 49.4868 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -94.596 | 1.63 | 1.847 / 23.8 | element 1 |
| 2 | -42.153 | 0.82 | air |  |
| 3 | -16.441 | 1 | 1.656922 / 57.2 | element 2 |
| 4 | -4436.504 | 0.53 | air | asphere |
| 5 | 2095.759 | 3.79 | 1.496978 / 69 | element 3 |
| 6 | -6.037 | 1 | 1.822592 / 34.5 | element 4 |
| 7 | -9.683 | 0.2 | air |  |
| 8 | -30.316 | 2.27 | 1.501953 / 68.4 | element 5 |
| 9 | -8.749 | 1 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -37.487 | 2.29 | 1.840778 / 24.3 | element 6, asphere, diffractive |
| 12 | -20.739 | 3.37 | air |  |
| 13 | -8.553 | 1.7 | 1.79659 / 43.7 | element 7 |
| 14 | -65.412 | d14 | air | asphere, diffractive, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -7181220 | 3.55653E-04 | 7.08831E-06 | -1.25702E-07 | 7.9911E-09 |
| 11 | 0 | 7.7E-05 | 3.8496E-07 | 1.2536E-08 | 0 |
| 14 | 0 | -1.302E-05 | -2.1712E-08 | 3.4243E-10 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 11 | -4.79650E-04 | -1.86720E-06 | -4.19190E-07 |
| 14 | 8.79170E-04 | -1.01810E-05 | 1.33450E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length without the diffractive terms | position 1 | 23.85 | mm | 0.0954 | printed | lens table of Example 1 in text.md |
| f_2 | focal length without the diffractive terms | position 2 | 40.16 | mm | 0.161 | printed | lens table of Example 1 in text.md |
| f_3 | focal length without the diffractive terms | position 3 | 67.91 | mm | 0.272 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the printed values, and the fields that go with them, fit the lens without its
  diffractive terms. With them it is 23.69, 40.01 and 67.87 mm. The last thickness is the paraxial
  focus with the diffractive terms.
- Diffractive terms: the sign convention is the usual one. The text says that the first diffractive
  surface is positive and has a negative C2, and real rays focus best so.
- The exponents of C4 and C6 are torn off in the text ("C4 = -1.86720e - C6 = -4.19190e - 06 07" and
  "C4 = -1.01810e - C6 = 1.33450e - 07 05"). They were put together as e-06 and e-07 for surface 11
  and e-05 and e-07 for surface 14: any other order spoils the focus.
- At the longest focal length real rays focus less well than in example 3. With the opposite sign of
  A4 or C4 of surface 14 the spot would be four times smaller, so one of them may be a misprint.
  Both are kept as printed.

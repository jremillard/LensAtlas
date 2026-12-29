# Optical disc lens or collimator, 4 elements, 4.2 mm, f/2.88

- lens: US6813099B2/example-2
- source: US6813099B2
- example: Example 2, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Corporation from the patent "Image pickup lens, image
pickup unit and portable terminal". It has 4 elements and 6 aspheric surfaces. The focal length is
4.2 mm at f/2.88.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.917 | 1.1 | 1.51633 / 64.1 | element 1 |
| 2 | -8.052 | 0.2 | air |  |
| 3 | infinity | 0.2 | air | stop in the patent, stop |
| 4 | -3.422 | 1.2 | 1.5304 / 56 | 3 in the patent, element 2, asphere |
| 5 | -1.083 | 0.31 | air | 4 in the patent, asphere |
| 6 | -0.732 | 0.86 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | -1.527 | 0.1 | air | 6 in the patent, asphere |
| 8 | 2.426 | 1.07 | 1.5304 / 56 | 7 in the patent, element 4, asphere |
| 9 | 2.322 | 1.787924 | air | 8 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 9.3136 | -3.4448E-02 | 5.0893E-02 | -1.5307E-01 | 1.6175E-01 | 0 |
| 5 | -0.43108 | 1.2203E-01 | -1.4423E-02 | 1.3706E-02 | 9.3593E-03 | 0 |
| 6 | -2.0012 | 1.1227E-01 | 2.2808E-03 | -8.6485E-03 | 7.5561E-03 | -2.0784E-03 |
| 7 | -0.63135 | 8.6765E-02 | 2.0515E-02 | -8.8726E-03 | -1.7046E-03 | 1.0461E-03 |
| 8 | -10.555 | -2.4045E-02 | -1.8158E-03 | 1.6815E-03 | -3.2175E-04 | -1.7803E-04 |
| 9 | -4.8737 | -4.2339E-02 | 9.328E-03 | -2.2008E-03 | 2.1697E-04 | -1.49E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.791 | mm | 0.00716 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Optical disc lens or collimator, 4 elements, 4.191 mm, f/2.88

- lens: US6813099B2/example-1
- source: US6813099B2
- example: Example 1, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.191
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Corporation from the patent "Image pickup lens, image
pickup unit and portable terminal". It has 4 elements and 6 aspheric surfaces. The focal length is
4.191 mm at f/2.88.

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
| 1 | 4.425 | 1.1 | 1.58313 / 59.4 | element 1 |
| 2 | -9.128 | 0.2 | air |  |
| 3 | infinity | 0.2 | air | stop in the patent, stop |
| 4 | -3.207 | 1.2 | 1.5304 / 56 | 3 in the patent, element 2, asphere |
| 5 | -1.092 | 0.34 | air | 4 in the patent, asphere |
| 6 | -0.726 | 0.86 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | -1.524 | 0.1 | air | 6 in the patent, asphere |
| 8 | 2.538 | 1.14 | 1.5304 / 56 | 7 in the patent, element 4, asphere |
| 9 | 2.712 | 1.793271 | air | 8 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 9.2194 | -1.908E-02 | 3.7888E-02 | -1.0177E-01 | 1.6135E-01 | 0 |
| 5 | -0.24383 | 1.3388E-01 | 1.4159E-02 | 9.8725E-03 | 2.117E-02 | 0 |
| 6 | -1.9189 | 1.1315E-01 | 8.993E-03 | -3.7643E-03 | 6.112E-03 | -3.2633E-03 |
| 7 | -0.337 | 8.3504E-02 | 2.4135E-02 | -5.177E-03 | -3.0505E-03 | 1.39E-03 |
| 8 | -11.949 | -2.2629E-02 | -1.7377E-03 | 1.6471E-03 | -3.3214E-04 | -1.8024E-04 |
| 9 | -4.4249 | -4.2296E-02 | 9.3689E-03 | -2.1952E-03 | 2.15E-04 | -1.52E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.191 | mm | 0.0168 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.795 | mm | 0.00718 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

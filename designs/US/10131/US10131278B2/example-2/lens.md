# Miniature camera lens, 6 elements, 5.35 mm

- lens: US10131278B2/example-2
- source: US10131278B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.35
- f_number: 2
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ricoh Company, Ltd. from the patent "Imaging lens, camera,
vehicle-mounted camera, sensing device, and vehicle-mounted sensing device". It has 6 elements and 8
aspheric surfaces. The focal length is 5.35 mm at f/2, with a half field of 34.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.955 | 1.57 | 1.51633 / 64.14 | element 1 |
| 2 | 2.728 | 0.81 | air |  |
| 3 | 11.857 | 1.27 | 1.6379 / 23.2 | element 2, asphere |
| 4 | 7.551 | 0.21 | air | asphere |
| 5 | infinity | 0.39 | air | stop |
| 6 | 123.611 | 4 | 1.804 / 46.58 | element 3 |
| 7 | -5.898 | 0.1 | air |  |
| 8 | 4.188 | 2.27 | 1.535 / 55.73 | element 4, asphere |
| 9 | -7.603 | 0.1 | air | asphere |
| 10 | -15.212 | 0.75 | 1.6379 / 23.2 | element 5, asphere |
| 11 | 3.584 | 1.18 | air | asphere |
| 12 | 3.876 | 2.35 | 1.535 / 55.73 | element 6, asphere |
| 13 | 6.803 | 0.3 | air | asphere |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.193002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -92.5 | -8.43119E-04 | -1.00948E-03 | 2.85035E-05 | 4.57584E-05 | -7.45152E-06 | 0 |
| 4 | -10.162 | -5.22554E-03 | 6.94189E-04 | -1.3609E-04 | -1.86765E-05 | 0 | 0 |
| 8 | 0 | -1.85022E-03 | -1.19403E-04 | -6.68767E-06 | 4.98962E-07 | 0 | 0 |
| 9 | 0 | -4.53856E-03 | 1.73429E-03 | -3.75978E-04 | 3.80547E-05 | -1.04693E-06 | -3.32079E-08 |
| 10 | 0 | -1.18613E-03 | 3.45615E-03 | -1.0219E-03 | 1.19018E-04 | -4.85957E-06 | 0 |
| 11 | -0.3701 | -3.62144E-03 | 5.1004E-03 | -1.05915E-03 | 7.12627E-05 | 0 | 0 |
| 12 | -6.08 | -1.04252E-03 | 2.25087E-04 | 2.69655E-05 | -3.95341E-06 | 0 | 0 |
| 13 | 0 | -1.01015E-02 | 7.35863E-05 | 9.26693E-06 | 3.91117E-06 | -6.82577E-07 | 2.31176E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.35 | mm | 0.0214 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints A10 = 1.86765E-05 for surface 4 and A14 = 3.32079E-08 for surface 9. With minus
  signs, which were lost, the lens is as sharp as the other examples, and example 1 has minus signs
  there. With the printed signs the image is blurred at 24 degrees.

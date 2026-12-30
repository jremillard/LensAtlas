# Wide-angle lens, 4 elements, 0.567 mm, f/2.82

- lens: US12455436B2/example-5
- source: US12455436B2
- example: Example 5, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.567
- f_number: 2.82
- half_field_deg: 58.98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 0.567 mm at f/2.82, with
a half field of 58.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 50 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.975 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.8573 | 0.15 | 1.63244 / 23.2 | element 1, asphere |
| 2 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 3 | infinity | 0.059 | 1.5229 / 50.3 | element 2 |
| 4 | 0.3037 | 0.34 | air | asphere |
| 5 | 0.3037 | 0.415 | 1.5229 / 50.3 | element 3, asphere |
| 6 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 7 | infinity | 0.085 | air |  |
| 8 | 0.8009 | 0.154 | 1.5229 / 50.3 | element 4, asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.537 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.020386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -23.3781 | 2.66512E-01 | -2.71827E-01 | 1.63073E-01 | -5.62573E-02 | 8.88364E-03 | -2.73299E-04 |
| 4 | -2.2384 | 2.57897E+00 | -4.6687E+00 | 3.27975E+01 | -1.09736E+02 | -2.86011E+01 | 2.64759E+02 |
| 5 | -2.86036 | 7.35985E+00 | -5.46684E+01 | 4.1257E+02 | -1.91827E+03 | 3.99088E+03 | -3.64844E+03 |
| 8 | -57.8612 | 3.28238E+00 | -4.1619E+01 | 3.46096E+02 | -1.62714E+03 | 3.94066E+03 | -3.81556E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.567 | mm | 0.006 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed back focus of 0.02 mm holds for the object at 50 mm; calculated: 0.020386 mm. It is not in
  the table above, because the focus for an object at infinity is another one.

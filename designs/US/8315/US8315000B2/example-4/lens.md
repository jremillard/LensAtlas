# Optical disc lens or collimator, 4 elements, 4.74 mm, f/2.47

- lens: US8315000B2/example-4
- source: US8315000B2
- example: Example 4, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.74
- f_number: 2.47
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.74 mm at f/2.47.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 9.968 | 1.2 | 1.5891 / 61.3 | element 1, asphere |
| 3 | -2.407 | 0.1 | air | asphere |
| 4 | 4.29 | 0.5 | 1.8331 / 24 | element 2, asphere |
| 5 | 2.037 | 1.04 | air | asphere |
| 6 | -3.586 | 1.29 | 1.53175 / 56 | element 3, asphere |
| 7 | -1.391 | 0.1 | air | asphere |
| 8 | 3.542 | 0.89 | 1.53175 / 56 | element 4, asphere |
| 9 | 1.224 | 1 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -19.9996 | -2.73576E-02 | -5.85376E-03 | -5.69809E-03 | 1.40914E-03 | 0 |
| 3 | 0.894189 | 3.35912E-04 | 4.92997E-03 | -2.22157E-03 | 4.39993E-04 | 0 |
| 4 | -5.65474 | -3.23668E-02 | 1.53147E-02 | -1.01472E-03 | -1.23208E-04 | 0 |
| 5 | -3.39895 | -1.1023E-02 | 6.02376E-03 | 3.53249E-04 | -8.9471E-05 | 0 |
| 6 | -0.966898 | 2.92377E-02 | -1.15388E-02 | 2.16238E-03 | -3.45669E-04 | 0 |
| 7 | -3.35097 | -2.29811E-02 | 3.34138E-03 | -3.42837E-04 | -7.7101E-05 | 1.5376E-05 |
| 8 | -3.46863 | -3.94713E-02 | 6.57952E-03 | -9.97574E-04 | 1.14879E-04 | -5.723E-06 |
| 9 | -4.41463 | -2.2825E-02 | 3.78798E-03 | -5.6335E-04 | 4.5717E-05 | -1.514E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.74 | mm | 0.019 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.63 | mm | 0.016 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

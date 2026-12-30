# Optical disc lens or collimator, 4 elements, 4.78 mm, f/2.88

- lens: US8315000B2/example-2
- source: US8315000B2
- example: Example 2, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.78
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.78 mm at f/2.88.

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
| 1 | infinity | 0.1 | air | stop |
| 2 | 6.808 | 1.22 | 1.6935 / 53.2 | element 1, asphere |
| 3 | -2.661 | 0.1 | air | asphere |
| 4 | 69.793 | 0.6 | 1.80542 / 26.1 | element 2, asphere |
| 5 | 2.975 | 0.85 | air | asphere |
| 6 | -3.255 | 1.19 | 1.53175 / 56 | element 3, asphere |
| 7 | -1.324 | 0.1 | air | asphere |
| 8 | 3.849 | 0.88 | 1.53175 / 56 | element 4, asphere |
| 9 | 1.269 | 1 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 3.75899 | -2.66961E-02 | -3.66287E-03 | -9.78487E-03 | 3.82192E-03 | 0 |
| 3 | 1.32136 | -3.08553E-03 | 6.71917E-03 | -2.67124E-03 | -3.0479E-05 | 0 |
| 4 | 20 | -2.77099E-02 | 1.67558E-02 | -1.64903E-03 | -5.32669E-04 | 0 |
| 5 | -3.28732 | -1.05208E-02 | 5.89783E-03 | 5.27868E-04 | -3.71589E-04 | 0 |
| 6 | -0.754816 | 2.9869E-02 | -1.46051E-02 | 2.3935E-03 | 3.55264E-04 | 0 |
| 7 | -3.12043 | -2.76708E-02 | 2.77646E-03 | -6.33587E-04 | 8.1043E-05 | 5.4264E-05 |
| 8 | -1.74948 | -4.83428E-02 | 5.99966E-03 | -6.02361E-04 | 1.04196E-04 | -1.0732E-05 |
| 9 | -4.7828 | -2.83562E-02 | 4.85224E-03 | -7.70495E-04 | 7.1819E-05 | -2.974E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.78 | mm | 0.0191 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.77 | mm | 0.018 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

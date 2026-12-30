# Miniature camera lens, 2 elements, 2.809 mm, f/2.88

- lens: US7948689B2/example-7
- source: US7948689B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.809
- f_number: 2.88
- half_field_deg: 31.27
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup device, and mobile terminal device". It has 2 elements and 4 aspheric surfaces. The focal
length is 2.809 mm at f/2.88, with a half field of 31.27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.274 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | infinity | -0.157 | air |  |
| 3 | 0.871 | 0.642 | 1.5934 / 68.3 | element 1, asphere |
| 4 | 1.486 | 0.5 | air | asphere |
| 5 | -7.182 | 1.38 | 1.48563 / 85.2 | element 2, asphere |
| 6 | -819.169 | 0.105 | air | asphere |
| 7 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 8 | infinity | 0.132 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -12.7903 | 2.22711E+00 | -9.9682E+00 | 3.80417E+01 | -7.8594E+01 | 6.58484E+01 | 0 | 0 |
| 4 | 0.0804455 | 3.64622E-01 | 5.83086E-01 | -2.62249E+00 | 1.9312E+01 | -6.84638E+00 | 1.19478E+02 | -4.39297E+02 |
| 5 | 24.2137 | 4.25517E-02 | -2.91434E+00 | 1.22332E+01 | -2.61567E+01 | 2.11307E+01 | 0 | 0 |
| 6 | 29.9854 | 5.49477E-02 | -1.22132E-01 | 4.0682E-02 | -7.94016E-03 | 2.66236E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.809 | mm | 0.0112 | printed | lens table of Example 7 in text.md |
| ih | image height of the chief ray, magnitude | 31.274 deg | 1.75 | mm | 0.035 | printed | lens table of Example 7 in text.md |
| bf | paraxial image distance from the last surface |  | 0.132 | mm | 0.006 | printed | last thickness of table 7 in text.md |
| f_e1 | focal length of surfaces 3 to 4 |  | 2.553 | mm | 0.0102 | printed | table 7 in text.md |
| f_e2 | focal length of surfaces 5 to 6 |  | -14.928 | mm | 0.0597 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

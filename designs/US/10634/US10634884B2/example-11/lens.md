# Wide-angle lens, 3 elements, 1.007 mm, f/3.49

- lens: US10634884B2/example-11
- source: US10634884B2
- example: Example 11, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.007
- f_number: 3.49
- half_field_deg: 78.74
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 2 aspheric surfaces. The focal length is 1.007 mm
at f/3.49, with a half field of 78.74 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.24 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 78.74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -245.415 | 0.48 | 1.5311 / 56 | element 1 |
| 2 | 1.163 | 2.01 | air | conic |
| 3 | 1.968 | 0.83 | 1.636 / 23.9 | element 2, asphere |
| 4 | -7.99 | 0.59 | air |  |
| 5 | infinity | 0.07 | air |  |
| 6 | infinity | 0.26 | air |  |
| 7 | 1.7 | 0.97 | 1.5311 / 56 | element 3 |
| 8 | -2.828 | 1.1 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.6 | 0 | 0 |
| 3 | 0 | -4.81834E-02 | -1.48225E-02 |
| 8 | 0 | -4.90845E-02 | 1.26506E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0067 | mm | 0.006 | printed | lens table of Example 11 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.1 | mm | 0.051 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The two plane surfaces 5 and 6 are the front and the back of the stop plate, 0.07 thick.
